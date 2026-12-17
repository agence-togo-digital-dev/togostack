# Historique des versions nationales

> **Livrable :** A6 du catalogue (préparation locale) · **État A3 :** `Projet` (aucune version nationale n'est encore `Publiée`) · **Disponibilité :** `Partielle`

## En bref

Cet historique recense uniquement les versions nationales des livrables et spécifications de la TOGOSTACK présentes dans ce dépôt. Conformément au [Processus de spécification (A3)](specification-process.md), les notes de version amont de GovStack ne sont pas transposées dans l'historique national.

> **Rappel important (A3) :** la présence d'un document dans ce dépôt ou sur le portail ne vaut pas publication officielle ni force opposable. Seules les versions `1.0.0` ou supérieures citées dans un acte de publication signé par le régulateur (`H2`) deviennent opposables.

## Conventions de numérotation nationales (A3)

- **Première rédaction (`Projet`)** : `0.x.y` (ou notations abrégées historiques telles que `v0.1`, `v0.2`, `v0.3` conservées à l'identique jusqu'à alignement formel).
- **Évolution après `1.0.0`** : `<majeur>.<mineur>.<correctif>-projet.n`, puis `<majeur>.<mineur>.<correctif>-candidate.n`.
- **Publication (`Publiée`)** : `1.0.0` ou supérieur, immuable (`PRO-02`), étiqueté `<identifiant>-<version>` dans le dépôt `G1` (`PRO-28`).
- **Proposition (`Proposition`)** : aucun numéro de version tant que le comité d'architecture n'a pas ouvert de projet.

## Inventaire des versions nationales disponibles (état de travail)

Les versions ci-dessous reproduisent exactement la notation figurant dans les documents sources d'origine :

| Livrable / Spécification | Identifiant | Version source exacte | Date source | État selon A3 | Remarque / Écart A3 |
|---|---|---|---|---|---|
| `A1` — Vision et doctrine du gouvernement natif IA | `togostack-vision` | `v0.3` (`0.3.0`) | 14/12/2026 | `Projet` | Notation abrégée `v0.3` en titre/fichier, `0.3.0` en fiche |
| `A10` — Présentation de la TOGOSTACK | `togostack-presentation` | `v0.1` (`0.1.0`) | 14/12/2026 | `Projet` | Séparée de `A1` par décision `DA-07` |
| `A2` — Charte de gouvernance | `togostack-gouvernance` | `v0.1` (`0.1.0`) | 14/12/2026 | `Projet` | — |
| `A3` — Processus de spécification | `togostack-processus` | `v0.1` (`0.1.0`) | 14/12/2026 | `Projet` | — |
| `A4` — Guide de contribution | `togostack-contribuer` | `v0.1` (`0.1.0`) | 14/12/2026 | `Projet` | — |
| `A5` — Glossaire | `togostack-glossaire` | `v0.1` (`0.1.0`) | 14/12/2026 | `Projet` | — |
| `A7` — Registre des décisions d'architecture | `togostack-decisions` | `v0.1` (`0.1.0`) | 14/12/2026 | `Projet` | 38 décisions (`DA-01` à `DA-38`) |
| `A8` — État des lieux de l'existant | `togostack-existant` | `v0.1` (`0.1.0`) | 14/12/2026 | `Projet` | Photographie datée du 14/12/2026 |
| `Catalogue des livrables` | Non attribué | `v0.2` (`V0.2`) | 15/12/2026 | `Proposition` (selon mention interne) | Écart avec A3 : porte un numéro `v0.2` bien que qualifié de « proposition » |
| `B1` — Architecture de référence | Non attribué | `v0.1` (`0.1`) | 17/12/2026 | `Projet` | Notation abrégée `0.1` |
| `B2` — Principes directeurs | Non attribué | `v0.1` (`0.1`) | 17/12/2026 | `Projet` | Notation abrégée `0.1` ; `P6` en hypothèse |
| `B4/B5/B6` — Cadre, exigences transversales et contrat natif IA | `togostack-cadre`, `togostack-cfr`, `togostack-cfr-ia` | `v0.1` (`0.1.0`) | 26/11/2026 | `Projet` | Repris avant création des instances (`A3 § 6.4`) |
| `C` — Identité et délégation | `togostack-bb-identite` | `v0.1` (`0.1.0`) | 26/11/2026 | `Projet` | Reprise avant création des instances (`A3 § 6.4`) |
| `C` — Médiateur d'échange | `togostack-bb-mediateur` | `v0.1.0` (`0.1.0`) | 12/12/2026 | `Projet` | Alignée sur GovStack Information Mediator `1.1.1` |

## Référence GovStack archivée

Les anciennes notes de version issues du clone GovStack (`release-notes/README.md` et `release-notes/23q4.md`, intitulé `# 26Q1`) sont conservées hors publication dans le dépôt (`_reference/govstack/release-notes/`) afin de préserver la provenance du clone sans les mêler à l'historique national.
