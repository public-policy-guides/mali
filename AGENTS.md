# Consignes pour les agents — repères socio-fiscaux (Mali)

Renvois seulement : le contenu vit dans le README, les notes et le socle.

- **Démarrer une session** : `uv run --project ../../socle-socio-fiscal ppg-session start .`
  (git du dépôt et de ses voisins, relais récents, taille de session ; réglages : `[session]` de
  `socle.toml`).
- **Backlog** : `docs/notes/backlog-2025-11-30.md`. Tout report y va, jamais seulement dans la conversation.
- **Présentation, installation, usage** : `README.md`.
- Sources et corpus de la sous-région : `${POLICY_GUIDES_SOURCES}/west-africa` (registre, notes) ; droit
  communautaire : `../core-uemoa` (dépôt `public-policy-guides/core-uemoa`, paquet `ppg_core_uemoa`).
- **Agents** : génériques du socle + propres au dépôt (`.pi/agents/herites/`), câblés par `socle.toml`
  (`ppg-agents --configure .`) ; ne jamais éditer les fichiers générés (`.pi/agents/*.md` hors
  `herites/`, `.claude/agents/`, `opencode.json`). Convention :
  `../../socle-socio-fiscal/docs/conventions/socle-et-surcharges.md`.

## Invariants

- Toujours `uv run` pour Python.
- Aucune affirmation sans source vérifiée.
- Ne pas committer sans relecture humaine, sauf consigne explicite.
- **Question à l'auteur** : l'inscrire aussitôt dans la file de décisions de roadmap
  (`cd ../roadmap && uv run python decisions.py ajouter < bloc.yml`, puis `publier.py decisions.yml -m …`), pour qu'elle
  apparaisse au tableau de bord ; un simple message intercom ne suffit pas. Le relais renvoie au numéro Q.
