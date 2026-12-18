"""Rejoue mécaniquement data/lois-de-finances.csv contre le corpus JO local.

Pour chaque ligne portant un fascicule et une page : le numéro de la loi doit figurer sur la
page citée, et chaque montant (recettes/dépenses) dans la page citée ou les 8 suivantes
(les articles d'équilibre suivent le titre). Lecture seule : pdftotext, aucun PDF modifié.

    uv run python scripts/verifier_lois_finances.py
"""

import csv
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

CORPUS = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser() / "official-gazettes" / "mali"
CSV = Path(__file__).resolve().parent.parent / "data" / "lois-de-finances.csv"


def texte_page(fascicule: str, page: int) -> str:
    _, annee, num = fascicule.split("-")
    ocr = CORPUS / "ocr" / f"{fascicule}.txt"
    if ocr.exists():
        pages = ocr.read_text().split("\f")
        brut = pages[page - 1] if page <= len(pages) else ""
    else:
        pdf = next(CORPUS.joinpath(annee).glob(f"mali-jo-{annee}-{num}*.pdf"))
        brut = subprocess.run(
            ["pdftotext", "-raw", "-f", str(page), "-l", str(page), str(pdf), "-"],
            capture_output=True, text=True,
        ).stdout
    t = re.sub(r"\s+", " ", brut)
    return unicodedata.normalize("NFD", t).encode("ascii", "ignore").decode().lower()


def espace(n: str) -> str:
    return f"{int(n):,}".replace(",", " ")


def main() -> int:
    anomalies = 0
    lignes = list(csv.DictReader(CSV.open()))
    for r in lignes:
        if not r["fascicule"] or not r["page"]:
            continue
        p = int(r["page"])
        page = texte_page(r["fascicule"], p)
        if r["numero_loi"]:
            aa, nn = r["numero_loi"].split("-")
            if not re.search(aa + r"\s?-?\s?0*" + nn.lstrip("0"), page):
                print(f"numéro absent : {r['annee_budgetaire']} {r['type']} {r['numero_loi']} {r['fascicule']} p.{p}")
                anomalies += 1
        elif r["annee_budgetaire"] not in page:
            # Indice sans numéro (projet inscrit en session, colonne « rectifiées ») :
            # l'exercice visé doit au moins figurer sur la page citée.
            print(f"exercice absent : {r['annee_budgetaire']} {r['type']} {r['fascicule']} p.{p}")
            anomalies += 1
        montants = [m for m in (r["recettes_totales"], r["depenses_totales"]) if m]
        if montants:
            suite = " ".join(texte_page(r["fascicule"], p + j) for j in range(9))
            for m in montants:
                e = espace(m)
                if e not in suite and e[:-4] not in suite and e.replace(" ", ".") not in suite:
                    print(f"montant absent : {r['annee_budgetaire']} {r['type']} {m} {r['fascicule']} p.{p}")
                    anomalies += 1
    print(f"{len(lignes)} lignes, {anomalies} anomalie(s)")
    return 1 if anomalies else 0


if __name__ == "__main__":
    sys.exit(main())
