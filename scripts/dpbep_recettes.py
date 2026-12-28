"""Prolonge `data/seriescache/ml-recettes-fiscales.csv` (EDEN 2018-2022) par 2023-2025 du TOFE des DPBEP.

Décision humaine du 2026-12-05 (EDEN indisponible) : la série « recettes fiscales » est prolongée par
le **tableau 6 du DPBEP 2027-2029** intégré au PLF 2027 (« Évolution des recettes et dons selon la
présentation du TOFE », colonnes « Réal », source DGTCP, mars 2026 ; p. 289 du PDF), segment marqué
dans la colonne `source` (la colonne `base` reste vide comme pour EDEN : le socle y lit une base de
comptes nationaux, et un libellé l'isolerait du ratio au PIB). Les paiements miniers exceptionnels sont **inclus** (décision C du 2026-12-05 :
ce sont des impôts ; réserve chiffrée au catalogue).

Contrôles :
  - raccord : le PLF 2026 (figure 10, p. 301 du PDF) donne 2022 = 1 590,7 = EDEN, 2023 = 1 901,8 et
    2024 = 2 185,2, à 0,2 Md près des valeurs lues ici ;
  - les lignes EDEN 2018-2022 du cache sont conservées telles quelles.

Le PDF est lu dans `${POLICY_GUIDES_SOURCES}/mali/corpus/national-sources/` (pdftotext, poppler).

    uv run scripts/dpbep_recettes.py [--dossier CHEMIN]
"""

import argparse
import csv
import re
import subprocess
import os
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache" / "ml-recettes-fiscales.csv"
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()  # racine commune des sources
DEFAUT = SOURCES / "mali" / "corpus" / "national-sources"
PLF_2027, PAGE_2027 = "plf-2027-mali.pdf", 289
PLF_2026, PAGE_2026 = "plf-2026-mali.pdf", 301
SOURCE = ("TOFE du DPBEP 2027-2029 (PLF 2027, tableau 6, p. 289 du PDF ; réalisé, DGTCP mars 2026 ; "
          "2025 provisoire)")
# Valeurs du PLF 2026, figure 10 (étiquettes d'un graphique : contrôle seulement).
CONTROLE_2026 = {2022: 1590.7, 2023: 1901.8, 2024: 2185.2}


def texte(pdf: Path, page: int) -> str:
    return subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), str(pdf), "-"],
                          check=True, capture_output=True, text=True).stdout


def nombre(s: str) -> float:
    return float(s.replace("\u202f", "").replace(" ", "").replace(",", "."))


def realise_2023_2025(pdf: Path) -> dict[int, float]:
    t = texte(pdf, PAGE_2027)
    if "Tableau 6" not in t:
        raise SystemExit(f"ARRET : tableau 6 introuvable p. {PAGE_2027}")
    ligne = next(l for l in t.splitlines() if re.match(r"\s*Recettes fiscales\s", l))
    # Colonnes : (Prév., Réal, Tx) × 2023, 2024, 2025, puis taux moyen. Nombres à espace insécable.
    v = re.findall(r"\d[\d  ]*,\d+%?", ligne.split("Recettes fiscales", 1)[1])
    v = [x for x in v if not x.endswith("%")]
    if len(v) != 6:
        raise SystemExit(f"ARRET : ligne inattendue : {ligne.strip()}")
    return {2023: nombre(v[1]), 2024: nombre(v[3]), 2025: nombre(v[5])}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dossier", type=Path, default=DEFAUT)
    a = ap.parse_args()
    neuf = realise_2023_2025(a.dossier / PLF_2027)
    t26 = texte(a.dossier / PLF_2026, PAGE_2026)
    for an, v in CONTROLE_2026.items():
        if f"{v:.1f}".replace(".", ",") not in t26.replace(" ", ""):
            raise SystemExit(f"ARRET : {v} introuvable dans le PLF 2026 p. {PAGE_2026}")
    with CACHE.open(encoding="utf-8") as f:
        eden = [r for r in csv.DictReader(f) if int(r["periode"]) <= 2022]
    assert [int(r["periode"]) for r in eden] == list(range(2018, 2023)), eden
    assert abs(float(eden[-1]["valeur"]) - CONTROLE_2026[2022]) < 0.05, eden[-1]
    for an in (2023, 2024):
        assert abs(neuf[an] - CONTROLE_2026[an]) < 0.25, (an, neuf[an])
    lignes = eden + [{"periode": an, "valeur": f"{v:.1f}", "base": "", "source": SOURCE}
                     for an, v in sorted(neuf.items())]
    with CACHE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["periode", "valeur", "base", "source"], lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)
    print(f"ml-recettes-fiscales : 2018-2022 EDEN + {neuf} (raccord 2022 et contrôle 2023-2024 OK)")


if __name__ == "__main__":
    main()
