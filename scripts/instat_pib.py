# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl"]
# ///
"""Rafraîchit l'instantané du PIB nominal du Mali depuis le classeur de l'INSTAT (base 2015).

Écrit `data/seriescache/ml-pib-nominal.csv` : PIB courant **base 2015 (SCN 2008), 1980-2023**,
rétropolation officielle de l'INSTAT — classeur `comptes-nationaux-scn2008_pub.xlsx`
(« Comptes Nationaux 2023 selon le SCN 2008 », cellule A1 datée du 2026-01-21), feuille
« PIB Courant », ligne « Produit intérieur brut au prix du marché » (milliards de FCFA).

Écrit aussi `data/seriescache/ml-pib-volume.csv` : PIB **en volume chaîné, référence 2015**
(feuille « PIB_Chaine », « PIB chaîné (base 100 = 2015) en milliards FCFA ») ; contrôle : volume
2015 = PIB courant 2015, et les croissances égalent la feuille « Croissance ». La feuille chaînée
s'arrête en 2022 alors que les comptes vont jusqu'en 2023 : **2023 = somme des quatre trimestres**
du classeur trimestriel INSTAT (`tab-pib-2t2026_pub.xlsx`, feuille « PIB_Trim_CHainé »),
après contrôle que cette somme égale l'annuel sur 2004-2022 (à 0,1 Md) et que la croissance 2023
qui en résulte égale la feuille « Croissance » (4,76 %).

Décision humaine du 2026-12-05 : **2024-2025 = somme des quatre trimestres provisoires** du classeur
trimestriel, pour le PIB courant (feuille « PIB_Trim_CRT_Milliards_FCFA ») comme pour le volume, avec
une source qui dit « provisoire, hors comptes annuels ». Contrôle : la somme des trimestres courants égale
l'annuel sur toutes les années communes (à 0,15 Md). Ces années sont à remplacer par les comptes annuels
quand l'INSTAT les publiera (le WDI 2024-2025 diffère : 16 226,6 et 17 498,1).

Cette série remplace la capture EDEN 2018-2022 (identique à ± 0,01 Md sur ces années) : EDEN
n'a repris la base 2015 qu'à partir de 2014, sans rétropolation.

Le classeur est lu dans un dossier local (par défaut
`${POLICY_GUIDES_SOURCES}/mali/corpus/national-sources/instat-cn/`, téléchargé le 2026-12-04 avec son empreinte
SHA-256) ; source : https://www.instat-mali.org/fr/publications/comptes-nationaux

    uv run scripts/instat_pib.py [--dossier CHEMIN]
"""

import argparse
import csv
from itertools import pairwise
import os
from pathlib import Path

import openpyxl

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()  # racine commune des sources
DEFAUT = SOURCES / "mali" / "corpus" / "national-sources" / "instat-cn"
CLASSEUR = "comptes-nationaux-scn2008_pub.xlsx"
TRIMESTRIEL = "tab-pib-2t2026_pub.xlsx"
FEUILLE_TRIM = "PIB_Trim_CHainé_Millards_Fcfa"
FEUILLE_TRIM_COURANT = "PIB_Trim_CRT_Milliards_FCFA"
LIBELLE_PIB = "Produit intérieur brut au prix du marché"
SOURCE = "INSTAT, comptes nationaux SCN 2008 base 2015, 1980-2023 (classeur du 2026-01-21)"


SOURCE_VOLUME = (
    "INSTAT, comptes nationaux SCN 2008, PIB chaîné référence 2015, 1980-2022 (classeur du 2026-01-21)"
)
SOURCE_VOLUME_TRIM = (
    "INSTAT, PIB trimestriel chaîné référence 2015, somme des trimestres (tab-pib-2t2026)"
)
SOURCE_PROVISOIRE = (
    "INSTAT, PIB trimestriel {quoi}, somme des trimestres provisoires (tab-pib-2t2026), "
    "hors comptes annuels"
)


def base_2015(dossier: Path, feuille: str = "PIB Courant") -> list[tuple[int, float]]:
    ws = openpyxl.load_workbook(dossier / CLASSEUR, read_only=True, data_only=True)[feuille]
    lignes = ws.iter_rows(values_only=True)
    next(lignes)
    annees = [(i, a) for i, a in enumerate(next(lignes)) if isinstance(a, int)]
    for l in lignes:
        if str(l[0] or "").strip() == LIBELLE_PIB:
            return [(a, round(float(l[i]), 1)) for i, a in annees if isinstance(l[i], int | float)]
    raise SystemExit("ligne PIB introuvable")


def annuel_trimestriel(dossier: Path, feuille: str = FEUILLE_TRIM) -> dict[int, float]:
    """PIB annuel = somme des quatre trimestres (années complètes seulement)."""
    ws = openpyxl.load_workbook(dossier / TRIMESTRIEL, read_only=True, data_only=True)[feuille]
    lignes = list(ws.iter_rows(values_only=True))
    entete = next(l for l in lignes if l and l[0] in ("Libellés", "Libellé branche"))
    pib = next(l for l in lignes if l and str(l[0] or "").strip() == "PIB")
    sommes: dict[int, list[float]] = {}
    for t, v in zip(entete, pib):
        if isinstance(t, str) and t.startswith("T") and isinstance(v, int | float):
            sommes.setdefault(int(t[-4:]), []).append(float(v))
    return {a: sum(vs) for a, vs in sommes.items() if len(vs) == 4}


def ecrire(nom: str, points: list[tuple[int, float]], source: str | dict[int, str]) -> None:
    with (CACHE / f"{nom}.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["periode", "valeur", "base", "source"])
        for a, v in points:
            s = source if isinstance(source, str) else source[a]
            w.writerow([a, f"{v:.1f}", "2015", s])
    print(f"{nom}: {points[0][0]}-{points[-1][0]} ({len(points)} ans)")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--dossier", type=Path, default=DEFAUT)
    dossier = p.parse_args().dossier
    courant = base_2015(dossier)
    volume = base_2015(dossier, "PIB_Chaine")
    croissance = dict(base_2015(dossier, "Croissance"))
    if dict(volume)[2015] != dict(courant)[2015]:
        raise SystemExit("volume 2015 différent du PIB courant 2015")
    for (_, v0), (a1, v1) in pairwise(volume):
        if abs((v1 / v0 - 1) * 100 - croissance[a1]) > 0.1:
            raise SystemExit(f"croissance {a1} incohérente avec la feuille Croissance")
    trim = annuel_trimestriel(dossier)
    for a, v in volume:
        if a in trim and abs(trim[a] - v) > 0.15:
            raise SystemExit(f"somme des trimestres {a} ({trim[a]:.1f}) différente de l'annuel ({v})")
    sources = {a: SOURCE_VOLUME for a, _ in volume}
    derniere = volume[-1][0]
    for a in sorted(dict(courant)):
        if a > derniere:  # années des comptes annuels absentes de la feuille chaînée
            v1 = trim[a]
            if abs((v1 / trim[a - 1] - 1) * 100 - croissance[a]) > 0.1:
                raise SystemExit(f"croissance trimestrielle {a} incohérente avec la feuille Croissance")
            volume.append((a, round(v1, 1)))
            sources[a] = SOURCE_VOLUME_TRIM
    trim_crt = annuel_trimestriel(dossier, FEUILLE_TRIM_COURANT)
    for a, v in courant:
        if a in trim_crt and abs(trim_crt[a] - v) > 0.15:
            raise SystemExit(f"somme des trimestres courants {a} ({trim_crt[a]:.1f}) ≠ annuel ({v})")
    src_courant = {a: SOURCE for a, _ in courant}
    for a in sorted(trim_crt):
        if a > courant[-1][0]:
            courant.append((a, round(trim_crt[a], 1)))
            src_courant[a] = SOURCE_PROVISOIRE.format(quoi="courant")
    for a in sorted(trim):
        if a > volume[-1][0]:
            volume.append((a, round(trim[a], 1)))
            sources[a] = SOURCE_PROVISOIRE.format(quoi="chaîné référence 2015")
    CACHE.mkdir(parents=True, exist_ok=True)
    ecrire("ml-pib-nominal", courant, src_courant)
    ecrire("ml-pib-volume", volume, sources)


if __name__ == "__main__":
    main()
