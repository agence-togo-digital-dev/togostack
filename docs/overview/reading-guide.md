# Organisation et mode de lecture du référentiel

> **Livrables :** Catalogue des livrables `v0.2` · Cadre B4 (`togostack-cadre` `v0.1`) · Processus A3 (`togostack-processus` `v0.1`) · **Disponibilité :** `Documentée`

## En bref

Le portail documentaire TOGOSTACK est structuré en **huit rubriques** stables, organisées autour d'une page unique par sujet et de liens croisés. Chaque page distingue clairement la **disponibilité documentaire** (contenu consultable) de l'**état normatif selon A3** (force opposable).

## Les huit rubriques du référentiel

| N° | Rubrique | Dossier | Contenu principal |
|---|---|---|---|
| 01 | **Vue d'ensemble** | `overview/` | Doctrine A1, présentation A10, principes B2, gouvernance A2, glossaire A5, processus A3, contribution A4, décisions A7, existant A8, historique |
| 02 | **Architecture** | `architecture/` | Architecture de référence B1, interopérabilité B3, cadre B4, exigences transversales B5, profils B7/B12, données B10/B13, résilience B9 |
| 03 | **Briques** | `building-blocks/` | Catalogue des 23 briques en 5 groupes fonctionnels, plan commun à 13 chapitres conforme à B4 |
| 04 | **IA native** | `ai-native/` | Contrat natif IA B6 (`IA-01..13`, `AGT-01..14`), MCP, A2A, délégation, supervision humaine, sûreté et observabilité |
| 05 | **Patrons de services** | `service-patterns/` | Périmètre B11 : principes de conception, parcours types, interfaces conversationnelles et canaux |
| 06 | **Cas d'usage** | `use-cases/` | Méthode D1 et six cas d'usage de référence D2 à D7 |
| 07 | **Implémentations sectorielles** | `sectoral-implementations/` | Principes d'extension, cadre et gabarit J1, interopérabilité, espaces **Santé** (`health/`) et **Agriculture** (`agriculture/`) |
| 08 | **Conformité** | `compliance/` | Cadre et niveaux de conformité (famille F), tests, interopérabilité, traçabilité et références normatives |

## Correspondance avec les dix familles du catalogue (`v0.2`)

| Famille | Intitulé dans le catalogue | Où la trouver sur le portail |
|---|---|---|
| **A** | Fondations et gouvernance (`A1`–`A10`) | [Vue d'ensemble](README.md) (`A9` modèle économique à rédiger) |
| **B** | Architecture et exigences transversales (`B1`–`B13`) | [Architecture](../architecture/README.md), [IA native](../ai-native/README.md), [Patrons de services](../service-patterns/README.md) |
| **C** | Spécifications de briques | [Briques](../building-blocks/README.md) |
| **D** | Cas d'usage de référence (`D1`–`D7`) | [Cas d'usage](../use-cases/README.md) |
| **E** | Guide de mise en œuvre (`E1`–`E9`) | À venir (guides opérationnels distincts des spécifications normatives) |
| **F** | Conformité, tests et catalogue (`F1`–`F11`) | [Conformité](../compliance/README.md) |
| **G** | Distribution de référence et bac à sable (`G1`–`G9`) | Référencé depuis [Processus A3](specification-process.md) et [Conformité](../compliance/README.md) (dépôts logiciels et environnements) |
| **H** | Cadre juridique et commande publique (`H1`–`H9`) | Publié par voie officielle et cité depuis [Conformité](../compliance/README.md) et [Processus A3](specification-process.md) |
| **I** | Communauté, formation et conduite du changement (`I1`–`I6`) | Accompagnement lié depuis la gouvernance et la mise en œuvre |
| **J** | Extensions sectorielles (`J1`–`J3`) | [Implémentations sectorielles](../sectoral-implementations/README.md) |

## Deux informations à ne pas confondre en tête de page

Chaque page distingue systématiquement deux dimensions :

1. **Disponibilité de la page** (`À venir`, `Partielle`, `Documentée`) : indique uniquement si le texte consultable est complet, partiel ou encore en préparation.
2. **État de la version selon A3** (`Proposition`, `Projet`, `Candidate`, `Publiée`, `Dépréciée`, `Retirée`, ou `Non renseigné`) : indique la valeur normative et juridique. Seul l'état **`Publiée`**, cité dans un acte de publication signé par le régulateur (`H2`), rend une version opposable. Une page `À venir` n'est pas une `Proposition` par défaut, et la présence d'un document dans Git ou GitBook ne vaut pas approbation.

## Conventions de citation et de niveau

- **Identifiants** : `togostack-[type]-[nom]` en minuscules sans accents (`togostack-cadre`, `togostack-cfr`, `togostack-cfr-ia`, `togostack-bb-[nom]`, `togostack-ext-[secteur]`, `togostack-uc-[nom]`).
- **Références d'exigences** : `[identifiant]#[REF]` (exemple : `togostack-cfr#SEC-03` ou `togostack-bb-identite-0.1.0#FR-14`).
- **Niveaux d'exigence** : `Doit` (obligation), `Devrait` (recommandation avec écart justifié), `Peut` (option), `Sans objet` (par décision écrite).

Pour les définitions complètes, consulter le [Glossaire (A5)](terminology-glossary.md) et le [Cadre de spécification (B4)](../architecture/specification-framework.md).
