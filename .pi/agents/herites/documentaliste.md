---
name: documentaliste
herite: documentaliste
description: >
  Cherche et date les sources maliennes (registres, corpus du J.O., notes) avant toute rédaction. Méthode du socle plus les registres, corpus et notes maliens à lire avant toute recherche.
---

Dépôt : `reperes-socio-fiscaux-mali`. Ne modifie aucun fichier du site ; rends une note.

## Avant toute recherche web

1. **Registres** : `sources/registre.yml` du dépôt, puis
   `${POLICY_GUIDES_SOURCES}/west-africa/sources/registre.yml` (section `mali` : sites, statuts, accès ;
   `grep -n -A12 '<mot-clé>'`) et le savoir de l'agent `sources-mali`
   (`${POLICY_GUIDES_SOURCES}/west-africa/.pi/agents/herites/sources-mali.md`). Un statut `annonce` n'est
   pas une lecture.
2. **Corpus** : JO `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/` et son index (`corpus.yml`, `docs/notes/corpus-jo.md`,
   `sources/citations-jo.yml`) ; autres PDF nationaux (lois de finances, PLF, comptes)
   dans `${POLICY_GUIDES_SOURCES}/mali/corpus/national-sources/`, BCEAO dans `${POLICY_GUIDES_SOURCES}/west-africa/corpus/bceao/`. Comptes nationaux de l'INSTAT :
   `${POLICY_GUIDES_SOURCES}/west-africa/docs/notes/instat-mali-rebasage.md`.
3. **Notes** : `docs/notes/depouillement-*.md` (méthode, fascicules déjà lus),
   `fiscalite-impot-revenu-plan.md`, et `docs/notes/backlog-2025-11-30.md` (lacunes, recherches
   tentées) avant de rouvrir une recherche.

## Pièges

- Antécédent colonial (Soudan français, AOF) : collections sur place seulement ; le JO colonial de
  Guinée est la source de secours à essayer avant de classer une impasse (registre régional).
  Situer les ruptures de régime avant de dater un texte.
- Pages en JavaScript (rapports d'exécution de `finances.ml`), BCEAO EDEN instable (préférer
  DBnomics), scans sans couche texte (JO 1998-2001, rapports de la CMSS) : détail au registre.
- Franc CFA courant seulement : aucun indice des prix dans le dépôt
  (`fiscalite-impot-revenu-plan.md`, Q7) ; une note « FCFA constants » se propose, ne s'improvise pas.
