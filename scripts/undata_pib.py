"""Instantanés du PIB nominal du Mali tirés de UNdata (table 1.1, « Official Country Data »).

UNdata rediffuse les comptes que l'INSTAT (et avant lui la DNSI) a transmis à la Division de statistique des
Nations unies, série par série, avec leur système de comptabilité nationale. Pour le Mali, la table 1.1 (emplois
du PIB, prix courants) contient quatre séries :

- série 10 (SCN 1968) : 1970-1980, année de base non indiquée ;
- série 20 (SCN 1968, base 1987) : 1981-2014 ;
- série 100 (SCN 1993, base 1997) : 1990-2023, égale à l'ancienne base de la BCEAO (EDEN) ;
- série 1000 (SCN 2008) : 2004-2025, égale à la base 2015 de l'INSTAT (`ml-pib-nominal`) à l'arrondi.

Années de base : colonne « Base Year » de la table 1.2 (20 : 1987 ; 100 : 1997). Le script écrit les trois
anciennes séries **brutes** (chacune dans sa base, sans raccord) dans `data/seriescache/`, un fichier de contrôle
`data/controles/ml-pib-undata-controles.csv` et le PIB de normalisation par période
(`ml-pib-nominal-normalisation`, règle Q87 a du 26/12/2026 : base officielle la plus récente couvrant l'année,
sans coefficient).

Pages lues dans le corpus régional (lecture seule) :
`${POLICY_GUIDES_SOURCES}/west-africa/corpus/mali/undata/undata-sna-g101-c466-pNN.html`.

    uv run python scripts/undata_pib.py [--dossier CHEMIN]
"""

from __future__ import annotations

import argparse
import csv
import os
from pathlib import Path

from ppg_core.undata_sna import tidy

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
CONTROLES = RACINE / "data" / "controles"
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()
DEFAUT = SOURCES / "west-africa" / "corpus" / "mali" / "undata"
PAYS = 466
SOURCE = "UNdata, National Accounts Official Country Data, table 1.1, Mali, série {s} ({sna}), capture du 2026-12-22"
SNA = {"10": "SCN 1968", "20": "SCN 1968", "100": "SCN 1993", "1000": "SCN 2008"}
ANCIENNES = {
    "10": ("ml-pib-nominal-undata-scn68-s10", "SCN 1968, année de base non indiquée (série UNdata 10)"),
    "20": ("ml-pib-nominal-undata-scn68-s20", "SCN 1968, base 1987 (série UNdata 20)"),
    "100": ("ml-pib-nominal-undata-scn93", "SCN 1993, base 1997 (série UNdata 100)"),
}
# (fichier du cache, base) par ordre de priorité : la base la plus récente d'abord.
NORMALISATION = [("ml-pib-nominal", "2015"), ("ml-pib-nominal-undata-scn93", "1997"),
                 ("ml-pib-nominal-undata-scn68-s20", "1987"), ("ml-pib-nominal-undata-scn68-s10", "SCN 1968")]
TOLERANCE = 0.15  # milliards : arrondi au dixième des deux côtés, plus marge
CHAMPS = ["periode", "valeur", "base", "source"]


def _lire_cache(nom: str) -> dict[int, float]:
    with open(CACHE / f"{nom}.csv", encoding="utf-8") as f:
        return {int(r["periode"]): float(r["valeur"]) for r in csv.DictReader(f)}


def _ecrire(chemin: Path, lignes: list[dict], champs: list[str]) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)


def agregats(dossier: Path) -> dict[tuple[str, str], dict[int, float]]:
    """{(série, code SCN): {année: milliards FCFA}} pour la table 1.1."""
    out: dict[tuple[str, str], dict[int, float]] = {}
    for r in tidy(dossier, 101, PAYS):
        if r["value"] is None or r["currency"] != "CFA franc":
            continue
        if r["code"] == "P.3" and r["item"] != "Final consumption expenditure":
            continue  # P.3 désigne aussi ses composantes
        out.setdefault((r["series"], r["code"]), {})[int(r["year"])] = r["value"] / 1e9
    return out


def normalisation() -> None:
    lignes: dict[int, dict] = {}
    for nom, base in NORMALISATION:
        with open(CACHE / f"{nom}.csv", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                y = int(r["periode"])
                if y not in lignes:
                    lignes[y] = {"periode": y, "valeur": r["valeur"], "base": base, "source": r["source"]}
    _ecrire(CACHE / "ml-pib-nominal-normalisation.csv", [lignes[y] for y in sorted(lignes)], CHAMPS)
    bornes: dict[str, list[int]] = {}
    for y in sorted(lignes):
        bornes.setdefault(lignes[y]["base"], []).append(y)
    print("ml-pib-nominal-normalisation : " + " ; ".join(f"base {b} {min(a)}-{max(a)}" for b, a in bornes.items()))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dossier", type=Path, default=DEFAUT)
    a = ap.parse_args(argv)
    ag = agregats(a.dossier)

    for s, (nom, base) in ANCIENNES.items():
        pib = ag[(s, "B.1*g")]
        _ecrire(CACHE / f"{nom}.csv",
                [{"periode": y, "valeur": f"{v:.1f}", "base": base, "source": SOURCE.format(s=s, sna=SNA[s])}
                 for y, v in sorted(pib.items())], CHAMPS)
        print(f"{nom}: {min(pib)}-{max(pib)}")

    instat = _lire_cache("ml-pib-nominal")
    eden = _lire_cache("ml-pib-nominal-eden-long")
    ctl = []

    def ajoute(controle, s, y, v, ref, tol):
        e = v - ref
        ctl.append({"controle": controle, "serie": s, "annee": y, "valeur": f"{v:.1f}", "reference": f"{ref:.1f}",
                    "ecart": f"{e:.1f}", "statut": "ok" if abs(e) <= tol else "ecart"})

    for y, v in sorted(ag[("1000", "B.1*g")].items()):
        if y in instat:  # 2024-2025 : millésime UNdata autre que le classeur INSTAT (écart ≤ 0,5 %)
            ajoute("serie 1000 = INSTAT base 2015", "1000", y, v, instat[y],
                   TOLERANCE if y <= 2023 else 0.005 * instat[y])
    for y, v in sorted(ag[("100", "B.1*g")].items()):
        if y in eden and y <= 2013:
            ajoute("serie 100 = EDEN ancienne base", "100", y, v, eden[y], max(TOLERANCE, 0.001 * eden[y]))
    for s in SNA:
        for y, v in sorted(ag[(s, "B.1*g")].items()):
            try:
                somme = ag[(s, "P.3")][y] + ag[(s, "P.5")][y] + ag[(s, "P.6")][y] - ag[(s, "P.7")][y]
            except KeyError:
                continue
            ajoute("PIB = P.3 + P.5 + P.6 - P.7", s, y, v, somme, max(TOLERANCE, 0.001 * v))
    _ecrire(CONTROLES / "ml-pib-undata-controles.csv", ctl,
            ["controle", "serie", "annee", "valeur", "reference", "ecart", "statut"])
    print(f"contrôles : {len(ctl)} lignes, {sum(r['statut'] == 'ecart' for r in ctl)} écarts")

    normalisation()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
