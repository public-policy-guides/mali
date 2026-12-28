# Consignes pour les agents — repères socio-fiscaux (Mali)

Renvois et particularités du pays seulement. Les règles communes vivent dans `~/.pi/agent/AGENTS.md` (suivi, backlog,
questions à l'auteur, délégation, mémoire, données, mode autonome) et dans les conventions du core
(`../core/docs/conventions/`, dont `rendre-compte.md`, `sources-citations-datation.md`, `core-et-surcharges.md`).

- **Démarrer une session** : `uv run ppg-session start .` (réglages : `[session]` de `socle.toml`).
- **Backlog** : `docs/notes/backlog-2025-11-30.md`.
- **Présentation, installation, usage** : `README.md`.
- **Sources de la sous-région** : `${POLICY_GUIDES_SOURCES}/west-africa` (registre, notes) ; corpus du *Journal officiel*
  du Mali : `~/data/policy-guides-sources/mali/corpus/official-gazettes/corpus_cache.db` ; droit communautaire et comptes
  nationaux UEMOA : `../core` (module `ppg_core.regions.uemoa`, agents de zone `../core/regions/uemoa`).
- **Données d'enquêtes** (EHCVM, EMOP, ELIM) : notes d'analyse des lots dans le dépôt privé
  `roadmap/docs/notes/donnees/mali/` (décision 3 b), jamais dans ce dépôt public.
- **Agents** : génériques du core + propres au dépôt (`.pi/agents/herites/`), câblés par `socle.toml`
  (`ppg-agents --configure .`) ; ne jamais éditer les fichiers générés (`.pi/agents/*.md` hors `herites/`,
  `.claude/agents/`, `opencode.json`).
- **Publication d'openfisca-mali** sur PyPI : prévenir directement `deploy` par intercom (avec réveil), en plus de roadmap
  (règle du 27/12) ; deploy monte la version sans attendre le relock du lundi.
