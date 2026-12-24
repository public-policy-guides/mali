#!/usr/bin/env python3
"""Contrôle : l'IPC en cache (IHPC base 2014, BCEAO/DBnomics) déflate une figure en escalier.

Le dépôt n'a pas de `tests/` (contrairement à Sénégal/Côte d'Ivoire) : ce script tient lieu de
contrôle de non-régression, à lancer après tout rafraîchissement de `data/seriescache/ml-ipc.csv`.

    uv run scripts/verifier_ipc_escalier.py
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import ppg_core.frise as frise

RACINE = Path(__file__).resolve().parent.parent


def main() -> int:
    chemin = RACINE / "data" / "seriescache" / "ml-ipc.csv"
    rows = list(csv.DictReader(chemin.open(encoding="utf-8")))
    assert len(rows) >= 50, f"série trop courte : {len(rows)} points"
    indice = {int(r["periode"]): float(r["valeur"]) for r in rows}
    assert indice.get(2014) == 100.0, "l'IHPC harmonisé UEMOA a pour base 2014 = 100"

    serie = {"x": [("2010-01-01", 100.0), ("2020-01-01", 150.0)]}
    lignes, base = frise.constants_escalier(serie, ["x"], indice=indice)
    assert base == max(indice)
    assert lignes, "constants_escalier n'a produit aucune ligne"

    print(f"OK : {len(rows)} points ({min(indice)}-{max(indice)}), base {base}, "
          f"{len(lignes)} lignes en monnaie constante.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
