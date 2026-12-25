# Public Policy Guide — Mali

**Site: <https://public-policy-guides.github.io/mali/>** · part of [Public Policy Guides](https://public-policy-guides.github.io/)

An open, sourced guide to the tax and social benefit legislation of Mali: what the law says, how it has changed, and where each rule comes from, with references to the official texts.

- **Status**: draft.
- **Read**: [Français](https://public-policy-guides.github.io/mali/fr/).
- **Feedback**: corrections and comments are welcome as [issues](https://github.com/public-policy-guides/mali/issues).

## Français

Guide ouvert et sourcé de la législation fiscale et sociale du Mali : ce que dit le droit, comment il a évolué, d’où vient chaque règle, avec renvoi aux textes officiels. État : ébauche. Site : <https://public-policy-guides.github.io/mali/>. Corrections et remarques bienvenues dans les *issues*.

## License

- **Code** (scripts, simulators, models): [GNU AGPL v3 or later](LICENSE). If you run a modified version as a service, you must offer its source code to its users.
- **Content** (texts, tables, series compiled for the guide): [Creative Commons Attribution-ShareAlike 4.0](LICENSE-content.txt) (CC BY-SA 4.0).
- Official texts quoted or reproduced remain subject to their own terms. To cite the guide, see [CITATION.cff](CITATION.cff).

Licence : code sous AGPL v3 ou ultérieure, contenu sous CC BY-SA 4.0.

## For maintainers (notes in French)

Guide des politiques publiques — dépôt du **Mali** : registre des sources, textes fiscaux et Journal officiel. Bâti
sur le cœur réutilisable `socle-socio-fiscal` (shared core, private) — ce
dépôt ne contient que le spécifique Mali.

### Contenu

| Élément | Rôle |
|---|---|
| `dispositifs/impot-revenu.yml` | lignée datée de l'impôt sur les traitements et salaires (ITS), validée par `socle.dispositif` |
| `glossaire.yml` | notions fiscales maliennes, validées par `socle.glossaire` |
| `site/` | volume Quarto (page impôt sur le revenu), rendu par `ppg-render` |
| `sources/registre.yml` | sources maliennes (à compléter), validées par `socle.registre` |

### Installation

```bash
uv sync            # tire le cœur ppg-core (dépôt privé public-policy-guides/core, via git SSH)
```

> Le **modèle OpenFisca du Mali** ([openfisca-mali](https://github.com/openfisca/openfisca-mali),
> dépôt voisin `../../openfisca-mali`) n'est pas une dépendance du rendu : ses paramètres sont
> capturés dans `data/instantanes.yml` (`ppg-snapshots`, chemins déclarés dans `dispositifs/*.yml`)
> et l'accord loi ↔ modèle se mesure par `ppg-agreement` (planchers dans `agreement.lock.yml`).

### Build du site

```bash
uv run ppg-render --root . --site site
```

### Tests

```bash
uv run --extra dev pytest -q
```
