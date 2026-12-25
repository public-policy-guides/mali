"""Contrôles minimaux du dépôt : chaque dispositif se charge, l'instantané du modèle se lit."""

from pathlib import Path

import pytest
import yaml

RACINE = Path(__file__).resolve().parents[1]
DISPOSITIFS = sorted((RACINE / "dispositifs").glob("*.yml"))


@pytest.mark.parametrize("chemin", DISPOSITIFS, ids=lambda p: p.stem)
def test_dispositif_se_charge(chemin):
    from ppg_core.dispositif import charger

    disp = charger(chemin)
    assert disp.id == chemin.stem


def test_instantane_lisible():
    data = yaml.safe_load((RACINE / "data" / "instantanes.yml").read_text(encoding="utf-8"))
    assert isinstance(data, dict) and data
