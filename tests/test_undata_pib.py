"""Instantanés UNdata du PIB nominal du Mali : contrôles figés (scripts/undata_pib.py)."""

import csv
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

# Défauts de la source, notés au catalogue (ml.pib_nominal_undata_*) : tout autre écart est une régression.
ECARTS_CONNUS = (
    {("serie 100 = EDEN ancienne base", "100", y) for y in (1993, 1995)}
    | {("PIB = P.3 + P.5 + P.6 - P.7", "10", y) for y in (1972, 1973, 1976, 1977, 1978, 1979, 1980)}
    | {("PIB = P.3 + P.5 + P.6 - P.7", "100", y) for y in range(2019, 2024)}
)


def _lignes(nom):
    with open(RACINE / "data" / "seriescache" / f"{nom}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _lire(nom):
    return {int(r["periode"]): float(r["valeur"]) for r in _lignes(nom)}


def test_controles_ecarts_connus_seulement():
    with open(RACINE / "data" / "controles" / "ml-pib-undata-controles.csv", encoding="utf-8") as f:
        lignes = list(csv.DictReader(f))
    assert len(lignes) > 100
    ecarts = {(r["controle"], r["serie"], int(r["annee"])) for r in lignes if r["statut"] == "ecart"}
    assert ecarts == ECARTS_CONNUS


def test_valeurs_lues_sur_les_pages():
    # undata-sna-g101-c466 : B.1*g, série 10 en 1970 = 76,3 Md ; série 20 en 1981 = 380,2 Md ;
    # série 100 en 1990 = 743,8 Md et en 2014 = 7 092,8 Md.
    assert _lire("ml-pib-nominal-undata-scn68-s10")[1970] == 76.3
    assert _lire("ml-pib-nominal-undata-scn68-s20")[1981] == 380.2
    scn93 = _lire("ml-pib-nominal-undata-scn93")
    assert scn93[1990] == 743.8 and scn93[2014] == 7092.8
    assert (min(scn93), max(scn93)) == (1990, 2023)


def test_normalisation_par_periode():
    lignes = _lignes("ml-pib-nominal-normalisation")
    annees = [int(r["periode"]) for r in lignes]
    assert annees == list(range(min(annees), max(annees) + 1))  # sans trou
    base = {int(r["periode"]): r["base"] for r in lignes}
    assert {base[y] for y in range(1970, 1980)} == {"SCN 1968"}
    assert {base[y] for y in range(1980, max(annees) + 1)} == {"2015"}
    # aucun coefficient : la valeur est celle de la série de la période
    instat = _lire("ml-pib-nominal")
    s10 = _lire("ml-pib-nominal-undata-scn68-s10")
    for r in lignes:
        y = int(r["periode"])
        assert float(r["valeur"]) == (instat[y] if base[y] == "2015" else s10[y])
