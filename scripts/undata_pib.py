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

Le calcul est celui du module commun `ppg_core.undata_pib` (repris du paquet régional 0.8.0 ; issu de ce script et de celui du Sénégal) ;
ce fichier n'en garde que les paramètres du Mali.

Pages lues dans le corpus national (lecture seule) :
`${POLICY_GUIDES_SOURCES}/mali/corpus/national-sources/undata/undata-sna-g101-c466-pNN.html`.

    uv run python scripts/undata_pib.py [--dossier CHEMIN]
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from ppg_core.undata_pib import TOLERANCE as T
from ppg_core.undata_pib import Egalite, Pays, run

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
CONTROLES = RACINE / "data" / "controles"
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()
DEFAUT = SOURCES / "mali" / "corpus" / "national-sources" / "undata"

ML = Pays(
    466, "ml", {"10": "SCN 1968", "20": "SCN 1968", "100": "SCN 1993", "1000": "SCN 2008"},
    {"10": ("ml-pib-nominal-undata-scn68-s10", "SCN 1968, année de base non indiquée (série UNdata 10)"),
     "20": ("ml-pib-nominal-undata-scn68-s20", "SCN 1968, base 1987 (série UNdata 20)"),
     "100": ("ml-pib-nominal-undata-scn93", "SCN 1993, base 1997 (série UNdata 100)")},
    "UNdata, National Accounts Official Country Data, table 1.1, Mali, série {s} ({sna}), capture du 2026-12-22",
    equalities=(
        # 2024-2025 : millésime UNdata autre que le classeur INSTAT (écart ≤ 0,5 %)
        Egalite("serie 1000 = INSTAT base 2015", "1000", "ml-pib-nominal",
                tolerance=lambda y, r: T if y <= 2023 else 0.005 * r),
        Egalite("serie 100 = EDEN ancienne base", "100", "ml-pib-nominal-eden-long",
                years=lambda y: y <= 2013, tolerance=lambda y, r: max(T, 0.001 * r)),
    ),
    # base la plus récente d'abord (règle Q87 a, sans coefficient)
    normalisation=(("ml-pib-nominal", "2015"), ("ml-pib-nominal-undata-scn93", "1997"),
                   ("ml-pib-nominal-undata-scn68-s20", "1987"), ("ml-pib-nominal-undata-scn68-s10", "SCN 1968")),
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dossier", type=Path, default=DEFAUT)
    a = ap.parse_args(argv)
    run(ML, a.dossier, CACHE, CONTROLES)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
