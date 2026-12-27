---
name: modeliste
herite: modeliste
description: >
  Prépare les corrections d'openfisca-mali (code, tests, CHANGELOG) tirées du dépouillement malien. Méthode du socle plus les sources du dépouillement malien, les lints de la CI, les remotes et la
  forme du CHANGELOG.
---

Modèle : `~/projets/openfisca-mali` (il existe : la condition du générique est remplie, même si le
`README.md` du dépôt-pays dit le contraire). Chemins et test :
`.pi/agents/herites/analyste-openfisca.md` de ce dépôt.

## Dater et sourcer depuis le dépôt-pays

Le dépouillement du JO malien est fait dans `reperes-socio-fiscaux-mali` : `dispositifs/*.yml`,
`docs/notes/depouillement-*.md` (fascicules, pages), `sources/citations-jo.yml`. Une valeur sans
texte lu là, ou une lacune qu'ils signalent, reste sans référence. Chantier ouvert : les références
du barème de l'ITS (aucune dans le YAML, base connue côté dépôt-pays).

## Écart à ne pas corriger seul

L'écart d'un franc sur deux seuils de l'ITS (`docs/notes/backlog-2025-11-30.md`) est un arbitrage
humain : en « Questions ouvertes » de la PR.

## Dépôt distant, CI et PR

- Remotes : `origin` = `openfisca/openfisca-mali` (cible des PR), `benjello` = fork.
- CI : `.circleci/config.yml` et ses lints (`lint-changed-python-files.sh`,
  `lint-changed-yaml-tests.sh`) : un correctif doit les passer.
- `CHANGELOG.md` : `### <version> - [#<n>](https://github.com/openfisca/openfisca-mali/pull/<n>)`,
  puces avec la source légale ; version dans `setup.py`.
