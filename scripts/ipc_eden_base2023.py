#!/usr/bin/env python3
"""Cache `ml-ipc-base2023` : l'IHPC annuel du Mali en base 2023, export direct d'EDEN (BCEAO).

EDEN (tableau 5, « IHPC - Indice des prix à la consommation annuel », Mali, ligne « Ensemble »,
série DDDSR3017A0BP) publie 2025 en base 2023 (2023 = 100), une décimale, quand le miroir DBnomics
(`ml-ipc`, base 2014) s'arrête en 2024. La ligne juxtapose deux échelles : 1971-1996 à l'ancienne
(valeurs égales à `ml-ipc`), 1997-2025 rebasés en 2023 (rupture 1996 → 1997 : 78,16 → 58,5). Seul le
segment 1997-2025 est repris ici. Il ne remplace pas `ml-ipc` : il le prolonge au-delà de 2024 par
sa variation (`prix: [ml-ipc, ml-ipc-base2023]` d'un bloc de plan, `socle.plan.lire_indice_prix`).

    uv run scripts/ipc_eden_base2023.py
"""
from __future__ import annotations

import csv
import os
from pathlib import Path

from ppg_core import cache

RACINE = Path(__file__).resolve().parent.parent
EXPORT = (Path(os.environ.get("POLICY_GUIDES_SOURCES", Path.home() / "data/policy-guides-sources"))
          / "west-africa/corpus/bceao/eden-direct-ihpc-ml-2026-12-18.csv")
CODE = "DDDSR3017A0BP"
DEBUT = 1997                      # premier point de l'échelle base 2023
SOURCE = ("BCEAO, EDEN (tableau 5, IHPC annuel, Mali, Ensemble, série DDDSR3017A0BP, "
          "base 2023), export direct du 2026-12-18")


def main() -> None:
    lignes = list(csv.reader(EXPORT.open(encoding="utf-8")))
    entete = next(li for li in lignes if li and li[0] == "CODE")
    ligne = next(li for li in lignes if li and li[0] == CODE)
    obs = []
    for annee, v in zip(entete[2:], ligne[2:]):
        if int(annee) >= DEBUT and v not in ("-", ""):
            obs.append({"periode": annee, "valeur": float(v.replace(",", ".")),
                        "base": "2023", "source": SOURCE})
    assert obs[-1]["periode"] >= "2025" and any(o["periode"] == "2023" and o["valeur"] == 100.0
                                                for o in obs), "base 2023 = 100 attendue"
    cache.ecrire("ml-ipc-base2023", obs, RACINE / "data" / "seriescache")
    print(f"ml-ipc-base2023 : {len(obs)} points ({obs[0]['periode']}-{obs[-1]['periode']})")


if __name__ == "__main__":
    main()
