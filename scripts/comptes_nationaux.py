# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl", "beautifulsoup4"]
# ///
"""Comptes nationaux du Mali : agrégats INSTAT (base 2015, SCN 2008) et tables UNdata/UNSD (SNA).

    uv run scripts/comptes_nationaux.py [--sources CHEMIN]

Lit les bruts du dépôt de données (`${POLICY_GUIDES_SOURCES}/west-africa/corpus/mali/`) :
- instat-cn/comptes-nationaux-scn2008_pub.xlsx, feuille « PIB Courant » (cellule A1 : 2026-01-21) ;
- undata/undata-sna-ml-g{101,103,502}-pNN.html (UNdata, tables 1.1, 1.3, 5.2 ; capturées le 2026-12-22).

Écrit, sous data/seriescache/ (une ligne par valeur, jamais de raccord entre éditions) :
- ml-cn-instat-agregats.csv  : VA par branche, PIB, emplois, 1980-2023, milliards FCFA ;
- ml-cn-undata-agregats.csv  : tables 1.1 (emplois du PIB) et 1.3 (PIB → épargne → capacité de financement,
  économie totale S.1), SNA 2008 et 1993 en lignes distinctes (colonne `sna`), milliards FCFA ;
- ml-cn-undata-va-secteurs.csv : table 5.2, valeur ajoutée brute par secteur institutionnel × branche, 2015-2023.
Écrit data/controles/ml-cn-controles.csv (toutes les identités testées, écart, tolérance, statut).
Aucune valeur n'est calculée dans les séries ; les contrôles seuls recalculent. Bilan court sur stdout.

Unité UNdata : la colonne dit « 1000 CFA franc » mais les valeurs sont en FCFA (2023 : P.3 = 12 983 831 000 000
= INSTAT 12 983,831 Md) ; divisées par 1e9 → milliards FCFA.
"""
import argparse, csv, glob, os, re
from collections import defaultdict
from pathlib import Path

import openpyxl
from bs4 import BeautifulSoup

RACINE = Path(__file__).resolve().parent.parent
CORPUS = Path(os.environ.get("POLICY_GUIDES_SOURCES", Path.home() / "data/policy-guides-sources")) / "west-africa/corpus/mali"
SORTIE = RACINE / "data/seriescache"
CONTROLES = RACINE / "data/controles/ml-cn-controles.csv"
XLSX = "comptes-nationaux-scn2008_pub.xlsx"
EDITION_INSTAT = "INSTAT, Comptes nationaux 2023 selon le SCN 2008 (classeur du 2026-01-21)"
EN_TETE = ["periode", "valeur", "base", "source"]

# ligne du classeur -> (code SCN 2008, secteur, variable, précision)
LIGNES = {
    3: ("B.1g", "S1", "va_secteur_primaire", "total du secteur primaire"),
    11: ("B.1g", "S1", "va_secteur_secondaire", "total du secteur secondaire"),
    30: ("B.1g", "S1", "va_secteur_tertiaire", "total du secteur tertiaire"),
    46: ("B.1g", "S1", "va_brute_totale", "« PIB aux coûts des facteurs » (= VA brute, avant impôts nets sur produits)"),
    47: ("D.21-D.31", "S1", "impots_nets_produits", ""),
    48: ("B.1*g", "S1", "pib_marche", "PIB au prix du marché (côté production)"),
    51: ("P.3", "S1", "consommation_finale", ""),
    52: ("P.3", "S14", "consommation_finale_menages", ""),
    53: ("P.3", "S13", "consommation_finale_apu", ""),
    54: ("P.3", "S15", "consommation_finale_isblsm", ""),
    55: ("P.5", "S1", "investissements", "formation brute de capital"),
    56: ("P.51", "S1", "fbcf", ""),
    57: ("P.51", "", "fbcf_privee", "privée, hors S.13 et entreprises publiques selon l'INSTAT (périmètre non précisé)"),
    58: ("P.51", "", "fbcf_publique", "publique (périmètre non précisé par l'INSTAT)"),
    59: ("P.52", "S1", "variation_stocks", ""),
    60: ("P.53", "S1", "objets_de_valeur", ""),
    61: ("B.11", "S2", "solde_echanges_exterieurs", "exportations − importations de biens et services"),
    62: ("P.6", "S2", "exportations", ""),
    63: ("P.7", "S2", "importations", ""),
    64: ("B.1*g", "S1", "pib_marche_emplois", "PIB au prix du marché (côté emplois, ligne de contrôle)"),
}
BRANCHES = list(range(4, 10)) + list(range(12, 29)) + list(range(31, 46))
TOL_PAR_VALEUR = 0.0005  # Md : l'INSTAT imprime au million de FCFA (3 décimales) dès 2015


def nom_col(c):
    return openpyxl.utils.get_column_letter(c)


def lire_instat(sources):
    wb = openpyxl.load_workbook(sources / "instat-cn" / XLSX, data_only=True)
    ws = wb["PIB Courant"]
    assert str(ws["A1"].value)[:10] == "2026-01-21", ws["A1"].value
    annees = {c: int(ws.cell(2, c).value) for c in range(2, ws.max_column + 1) if isinstance(ws.cell(2, c).value, (int, float))}
    assert min(annees.values()) == 1980 and max(annees.values()) == 2023
    out, val = [], {}
    for r in list(LIGNES) + BRANCHES:
        libelle = str(ws.cell(r, 1).value).strip()
        if r in LIGNES:
            code, sect, var, prec = LIGNES[r]
        else:
            code, sect, var, prec = "B.1g", "S1", "va_branche", ""
        for c, a in annees.items():
            v = ws.cell(r, c).value
            if v is None:
                continue  # case vide : laissée vide
            val[(r, a)] = float(v)
            out.append(dict(periode=a, valeur=repr(round(float(v), 6)), base="2015",
                            source=f"{XLSX}, feuille « PIB Courant », {nom_col(c)}{r}",
                            code=code, secteur=sect, variable=var, branche=libelle if var == "va_branche" else "",
                            ligne_imprimee=libelle, precision=prec, edition=EDITION_INSTAT))
    return out, val, sorted(set(annees.values()))


def lire_undata(sources, groupe):
    out = []
    for f in sorted(glob.glob(str(sources / f"undata/undata-sna-ml-g{groupe}-p*.html"))):
        s = BeautifulSoup(open(f, encoding="utf-8"), "html.parser")
        n = 0
        for i, r in enumerate(s.find_all("tr")):
            c = [x.get_text(strip=True) for x in r.find_all("td")]
            if len(c) < 12 or c[0] != "Mali":
                continue
            n += 1
            out.append(dict(table=c[1], sous_groupe=" / ".join(x for x in c[2:-9] if x), item=c[-9], code=c[-8],
                            periode=int(c[-7]), sna=c[-4], valeur=int(c[-2].replace(",", "")) / 1e9,
                            source=f"UNdata, SNA, Mali, table {c[1]}, {os.path.basename(f)}, ligne {n}"))
    return out


def ecrire(nom, lignes):
    SORTIE.mkdir(parents=True, exist_ok=True)
    champs = list(lignes[0])
    with open(SORTIE / nom, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=champs)
        w.writeheader()
        w.writerows(lignes)


# Écarts hors tolérance expliqués (règle, année) -> explication. Aucun masquage : le statut reste visible.
EXCEPTIONS = {
    ("1.3 B.9 = B.8g + D.9 net − P.5", 2015): "écart de exactement −8,000 Md : poste non détaillé par UNdata (acquisitions nettes d'actifs non produits NP, K.2) ou incohérence de la publication ; non résolu faute de détail",
}

SECT = {"Total economy": "S1", "Non-financial corporations": "S11", "Financial corporations": "S12",
        "General government": "S13", "Households": "S14", "Non-profit institutions serving households": "S15"}
NOMS_UN = {"1.1": "agrégats PIB (emplois)", "1.3": "économie totale S.1 (revenu, épargne)"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", type=Path, default=CORPUS)
    a = ap.parse_args()
    ctl = []

    def test(serie, regle, periode, ecart, tol, refs):
        statut = "ok" if abs(ecart) <= tol + 1e-9 else "ECART"
        if statut == "ECART" and (regle, periode) in EXCEPTIONS:
            statut, refs = "expliqué", refs + " ; " + EXCEPTIONS[(regle, periode)]
        ctl.append(dict(serie=serie, regle=regle, periode=periode, ecart=f"{ecart:.6f}", tolerance=f"{tol:.6f}",
                        statut=statut, references=refs))

    # ---- INSTAT
    inst, v, annees = lire_instat(a.sources)
    ecrire("ml-cn-instat-agregats.csv", inst)
    for y in annees:
        g = lambda *rs: sum(v[(r, y)] for r in rs)
        for tot, rs in ((3, range(4, 10)), (11, range(12, 29)), (30, range(31, 46))):
            test("instat", f"VA secteur ({tot}) = somme des branches", y, v[(tot, y)] - g(*rs), TOL_PAR_VALEUR * (len(rs) + 1), f"L{tot}=ΣL{rs[0]}-{rs[-1]}")
        test("instat", "VA brute (L46) = secteurs primaire+secondaire+tertiaire", y, v[(46, y)] - g(3, 11, 30), 4 * TOL_PAR_VALEUR, "L46=L3+L11+L30")
        test("instat", "PIB (L48) = VA brute + impôts nets sur produits", y, v[(48, y)] - g(46, 47), 3 * TOL_PAR_VALEUR, "L48=L46+L47")
        test("instat", "consommation finale (L51) = ménages+APU+ISBLSM", y, v[(51, y)] - g(52, 53, 54), 4 * TOL_PAR_VALEUR, "L51=L52+L53+L54")
        test("instat", "FBCF (L56) = privée+publique", y, v[(56, y)] - g(57, 58), 3 * TOL_PAR_VALEUR, "L56=L57+L58")
        test("instat", "investissements (L55) = FBCF+stocks+objets de valeur", y, v[(55, y)] - g(56, 59, 60), 4 * TOL_PAR_VALEUR, "L55=L56+L59+L60")
        test("instat", "solde extérieur (L61) = exportations − importations", y, v[(61, y)] - (v[(62, y)] - v[(63, y)]), 3 * TOL_PAR_VALEUR, "L61=L62-L63")
        test("instat", "PIB emplois (L64) = C + I + solde extérieur", y, v[(64, y)] - g(51, 55, 61), 4 * TOL_PAR_VALEUR, "L64=L51+L55+L61")
        test("instat", "PIB production (L48) = PIB emplois (L64)", y, v[(48, y)] - v[(64, y)], 2 * TOL_PAR_VALEUR, "L48=L64")
    # ---- UNdata 1.1 et 1.3
    un = lire_undata(a.sources, "101") + lire_undata(a.sources, "103")
    ecrire("ml-cn-undata-agregats.csv", [dict(periode=r["periode"], valeur=repr(round(r["valeur"], 6)), base=f"SNA {r['sna']}",
            source=r["source"], table=r["table"], code=r["code"], item=r["item"], sna=r["sna"],
            edition="UNSD, Official Country Data (UNdata), consulté le 2026-12-22") for r in un])
    t = defaultdict(dict)  # (table, sna, année) -> item -> valeur
    for r in un:
        t[(r["table"], r["sna"], r["periode"])][(r["code"], r["item"])] = r["valeur"]
    def u(k, code, debut):
        r = [x for (c, i), x in t[k].items() if c == code and i.startswith(debut)]
        assert len(r) == 1, (k, code, debut, r)
        return r[0]
    for (tab, sna, y), d in sorted(t.items()):
        k = (tab, sna, y)
        tol = 0.0005
        if tab == "1.1" and sna == "2008":
            if any(c == "P.61" for c, _ in d):
                test("undata", "1.1 P.6 = P.61+P.62", y, u(k, "P.6", "Exports of goods and services") - u(k, "P.61", "Exports of goods") - u(k, "P.62", ""), 3 * tol, "P.6,P.61,P.62")
            test("undata", "1.1 P.5 = P.51+P.52+P.53", y, u(k, "P.5", "Gross capital") - u(k, "P.51", "") - u(k, "P.52", "") - u(k, "P.53", ""), 4 * tol, "P.5,P.51-53")
            pib = u(k, "B.1*g", "")
            test("undata", "1.1 B.1*g = P.3+P.5+P.6−P.7", y, pib - (u(k, "P.3", "Final consumption") + u(k, "P.5", "Gross capital") + u(k, "P.6", "Exports of goods and services") - abs(u(k, "P.7", "Less"))), 4 * tol, "B.1*g,P.3,P.5,P.6,P.7")
        if tab == "1.3" and sna == "2008" and any(c == "B.5*g" for c, _ in d):
            pib = u(k, "B.1*g", "")
            test("undata", "1.3 B.5*g = B.1*g + D.1 net + D.4 net", y, u(k, "B.5*g", "") - (pib + u(k, "D.1", "Plus: Compensation of employees - from and to") + u(k, "D.4", "Plus: Property income - from and to")), 4 * tol, "B.5*g")
            test("undata", "1.3 B.6g = B.5*g + transferts courants nets", y, u(k, "B.6g", "") - (u(k, "B.5*g", "") + u(k, "D5+D61+D62", "Plus: Current transfers - from and to")), 3 * tol, "B.6g")
            test("undata", "1.3 B.8g = B.6g − P.3", y, u(k, "B.8g", "") - (u(k, "B.6g", "") - u(k, "P.3/P.4", "")), 3 * tol, "B.8g")
            test("undata", "1.3 B.9 = B.8g + D.9 net − P.5", y, u(k, "B.9", "") - (u(k, "B.8g", "") + u(k, "D.9", "Plus: Capital transfers - from and to") - u(k, "P.5", "")), 4 * tol, "B.9")
            test("undata", "1.3 D.1 net = reçu − versé", y, u(k, "D.1", "Plus: Compensation of employees - from and to") - u(k, "D.1", "Plus: Compensation of employees - from the") + u(k, "D.1", "Less: Compensation"), 3 * tol, "D.1")
            test("undata", "1.3 transferts courants net = reçu − versé", y, u(k, "D5+D61+D62", "Plus: Current transfers - from and to") - u(k, "D.5-D.7", "Plus:  Current transfers - from") + u(k, "D.5-D.7", "Less:  Current transfers"), 3 * tol, "D5+D61+D62")
            test("undata", "1.3 B.1*g (UNdata) = PIB INSTAT", y, pib - v[(48, y)] if y <= 2023 else 0, 0.0006, "L48")
    for (tab, sna, y), d in sorted(t.items()):  # 1.1 contre INSTAT (2008, 2015-2023)
        if tab == "1.1" and sna == "2008" and y <= 2023 and y >= 2015:
            for code, debut, r in (("P.3", "Final consumption", 51), ("P.5", "Gross capital", 55), ("P.51", "Gross fixed", 56), ("P.6", "Exports of goods and services", 62)):
                test("undata", f"1.1 {code} (UNdata) = INSTAT L{r}", y, u((tab, sna, y), code, debut) - v[(r, y)], 0.0006, f"L{r}")
    # ---- UNdata 5.2
    va = []
    for r in lire_undata(a.sources, "502"):
        va.append(r)
    sect = defaultdict(dict)
    rows = []
    for f in sorted(glob.glob(str(a.sources / "undata/undata-sna-ml-g502-p*.html"))):
        s = BeautifulSoup(open(f, encoding="utf-8"), "html.parser")
        n = 0
        for tr in s.find_all("tr"):
            c = [x.get_text(strip=True) for x in tr.find_all("td")]
            if len(c) < 12 or c[0] != "Mali":
                continue
            n += 1
            rows.append(dict(periode=int(c[-7]), secteur=SECT[c[2]], branche_cita=c[-8], branche=c[-9],
                             code="B.1g" if c[-8] == "B.1g" else "", valeur=int(c[-2].replace(",", "")) / 1e9,
                             source=f"UNdata, SNA, Mali, table 5.2, {os.path.basename(f)}, ligne {n}"))
    for r in rows:
        sect[(r["periode"], r["secteur"])][r["branche_cita"]] = r["valeur"]
    ecrire("ml-cn-undata-va-secteurs.csv", [dict(periode=r["periode"], valeur=repr(round(r["valeur"], 6)), base="SNA 2008",
        source=r["source"], secteur=r["secteur"], code=r["code"] or "B.1g (branche)", branche_cita=r["branche_cita"], branche=r["branche"],
        edition="UNSD, Official Country Data (UNdata), consulté le 2026-12-22") for r in rows])
    for (y, s_), d in sorted(sect.items()):
        if "B.1g" in d:
            comp = [x for k, x in d.items() if k not in ("B.1g", "C")]
            test("undata-5.2", f"5.2 {s_} : B.1g = somme des branches (hors « dont » C)", y, d["B.1g"] - sum(comp), 0.0005 * (len(comp) + 1), f"{s_},B.1g,{len(comp)} branches")
    for y in sorted({y for y, _ in sect}):
        for b in sect[(y, "S1")]:
            parts = [sect[(y, s_)][b] for s_ in ("S11", "S12", "S13", "S14", "S15") if b in sect.get((y, s_), {})]
            test("undata-5.2", f"5.2 {b} : S1 = S11+S12+S13+S14+S15", y, sect[(y, "S1")][b] - sum(parts), 0.0005 * (len(parts) + 1), f"{b},{len(parts)} secteurs")
        if y in {p for (p, _a) in v}:
            test("undata-5.2", "5.2 B.1g S1 (UNdata) = VA brute INSTAT (L46)", y, sect[(y, "S1")]["B.1g"] - v[(46, y)], 0.002, "L46")
    CONTROLES.parent.mkdir(parents=True, exist_ok=True)
    with open(CONTROLES, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ctl[0]))
        w.writeheader(); w.writerows(ctl)
    from collections import Counter
    c = Counter((x["serie"], x["statut"]) for x in ctl)
    print(f"instat : {len(inst)} valeurs, {annees[0]}-{annees[-1]} ; undata 1.1/1.3 : {len(un)} ; undata 5.2 : {len(rows)}")
    for k, n in sorted(c.items()):
        print(f"contrôles {k[0]} {k[1]} : {n}")
    for x in ctl:
        if x["statut"] != "ok":
            print("  ECART", x["serie"], x["periode"], x["regle"][:60], x["ecart"])


if __name__ == "__main__":
    main()
