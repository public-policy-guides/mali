# /// script
# requires-python = ">=3.11"
# dependencies = ["pytest"]
# ///
"""Tests de ml-cn-* : valeurs relues sur la feuille/page source et absence d'échec de contrôle.
    uv run --with pytest pytest scripts/test_comptes_nationaux.py
"""
import csv
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "data"


def lire(nom):
    return list(csv.DictReader(open(R / "seriescache" / f"{nom}.csv", encoding="utf-8")))


def val(rows, **k):
    r = [x for x in rows if all(x[a] == str(b) for a, b in k.items())]
    assert len(r) == 1, (k, len(r))
    return float(r[0]["valeur"])


def test_instat_valeurs():
    r = lire("ml-cn-instat-agregats")  # feuille « PIB Courant » : B48 (1980), AS48 (2023), AS52, AS53
    assert abs(val(r, periode=1980, variable="pib_marche") - 571.376567) < 1e-5
    assert abs(val(r, periode=2023, variable="pib_marche") - 15029.55) < 1e-6
    assert abs(val(r, periode=2023, variable="consommation_finale_apu") - 1934.573) < 1e-6
    assert abs(val(r, periode=2023, variable="fbcf") - 3150.114) < 1e-6


def test_undata_valeurs():
    a = lire("ml-cn-undata-agregats")  # table 1.1, 2025 et table 1.3, 2023
    assert abs(val(a, periode=2025, table="1.1", code="B.1*g", sna="2008") - 18180.619412) < 1e-5
    assert abs(val(a, periode=2023, table="1.3", code="B.8g", sna="2008") - 2724.375) < 1e-6
    s = lire("ml-cn-undata-va-secteurs")  # table 5.2
    assert abs(val(s, periode=2023, secteur="S11", branche_cita="B.1g") - 3994.605) < 1e-6


def test_aucun_echec_de_controle():
    c = list(csv.DictReader(open(R / "controles/ml-cn-controles.csv", encoding="utf-8")))
    assert len(c) > 700
    assert {x["statut"] for x in c} <= {"ok", "expliqué"}
    assert sum(x["statut"] == "expliqué" for x in c) == 1
