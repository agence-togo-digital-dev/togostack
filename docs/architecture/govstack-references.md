# Références externes GovStack et Cloud souverain

> **Statut :** Document informatif uniquement (aucune exigence nationale opposable). Les originaux issus du clone GovStack sont archivés hors publication dans le dépôt (`_reference/govstack/`).

## Séparation entre cadre national et références externes

Conformément aux principes d'architecture et au [Processus de spécification (A3)](../overview/specification-process.md), toute exigence opposable relève exclusivement du [Cadre national](specification-framework.md) et des [Exigences transversales](cross-cutting-requirements.md). Les documents ci-dessous proviennent du dépôt amont [GovStack Specifications](https://specs.govstack.global/) et constituent uniquement des références méthodologiques ou techniques.

## Inventaire des références GovStack archivées dans le dépôt

| Ancien chemin du dépôt | Archive hors publication (`_reference/govstack/`) | Usage dans la migration TOGOSTACK |
|---|---|---|
| `technical-specifications/building-blocks.md` | `_reference/govstack/technical-specifications/building-blocks.md` | Liste des 14 briques GovStack ; correspondance documentée dans le [Catalogue des 23 briques](../building-blocks/README.md) |
| `digital-sovereignty-cloud-infrastructure/` (`README.md`, `abstract.md`, `architectural-graphics.md`, `digital-sovereign-cloud-technology.md`, `digital-sovereignty-considerations.md`) + `.gitbook/assets/CL1.png`–`CL8.png` | `_reference/govstack/digital-sovereignty-cloud-infrastructure/` et `_reference/govstack/.gitbook/assets/` | Analyse de souveraineté numérique et exemple *Sovereign Cloud Stack (SCS)* — rattaché à l'étude des [Profils de déploiement](deployment-profiles.md) (sans valeur normative nationale) |
| `building-blocks/messaging/` (`README.md`, `project-overview.md`, `img/*.png`) | `_reference/govstack/building-blocks/messaging/` | Reprise brute issue de GovStack Messaging BB (non validée côté national) ; la brique nationale `togostack-bb-messagerie` reste « À venir » |
| `release-notes/` (`README.md`, `23q4.md` intitulé `# 26Q1`) | `_reference/govstack/release-notes/` | Historique GovStack non transposé dans l'[Historique des versions nationales](../overview/version-history.md) |
| `contributing.md`, `SUMMARY.md`, `README.md` | `_reference/govstack/` | Configuration et guides amont remplacés par la gouvernance nationale A2/A3/A4 |

## Liens externes GovStack de référence

- Architecture GovStack : <https://specs.govstack.global/architecture>
- Catalogue des briques GovStack : <https://specs.govstack.global/technical-specifications/building-blocks>
- Modèle et gabarit de spécification GovStack : <https://specs.govstack.global/architecture/5-specification-framework/5.4-specification-template>
- Cloud Infrastructure (GovStack) : <https://specs.govstack.global/cloud-infrastructure>
- Sovereign Cloud Stack (SCS, cité dans les documents archivés) : <https://docs.scs.community/docs>
