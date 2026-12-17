# Organisation et mode de lecture du référentiel

## En bref

Le portail documentaire TOGOSTACK est structuré en **huit rubriques** stables, organisées autour d'une page de référence par sujet et de liens croisés. Chaque spécification distingue clairement sa version normative et son état dans le cycle de vie.

## Les huit rubriques du référentiel

| N° | Rubrique | Dossier | Contenu principal |
|---|---|---|---|
| 01 | **Vue d'ensemble** | `overview/` | Doctrine, principes directeurs, gouvernance, glossaire, processus de spécification, contribution, décisions d'architecture, état de l'existant, historique |
| 02 | **Architecture** | `architecture/` | Architecture de référence, interopérabilité, cadre de spécification, exigences transversales, profils de déploiement, données, résilience |
| 03 | **Briques** | `building-blocks/` | Catalogue des 23 briques en 5 groupes fonctionnels et plan commun à 13 chapitres |
| 04 | **IA native** | `ai-native/` | Contrat natif IA (`IA-01..13`, `AGT-01..14`), protocoles MCP et A2A, délégation, supervision humaine, sûreté et observabilité |
| 05 | **Patrons de services** | `service-patterns/` | Principes de conception, parcours types, interfaces conversationnelles et canaux |
| 06 | **Cas d'usage** | `use-cases/` | Méthode commune et six cas d'usage de référence |
| 07 | **Implémentations sectorielles** | `sectoral-implementations/` | Principes d'extension, cadre et gabarit des espaces sectoriels, **Santé** et **Agriculture** |
| 08 | **Conformité** | `compliance/` | Cadre et niveaux de conformité, suites de tests, interopérabilité, matrices de traçabilité et références normatives |

## États des spécifications

Toute version d'une spécification passe par six états définis dans le [Processus de spécification](specification-process.md) : `Proposition`, `Projet`, `Candidate`, `Publiée`, `Dépréciée`, `Retirée`. Seule une version **`Publiée`**, désignée par un acte de publication signé par le régulateur, a force opposable.

Les pages portant la mention **« À venir »** correspondent à des sujets dont la spécification est en attente de rédaction ; cette mention n'emporte ni statut `Proposition` ni approbation préalable.

## Conventions de citation et niveaux d'exigence

- **Identifiants** : `togostack-[type]-[nom]` en minuscules sans accents (`togostack-cadre`, `togostack-cfr`, `togostack-cfr-ia`, `togostack-bb-[nom]`, `togostack-ext-[secteur]`, `togostack-uc-[nom]`).
- **Références d'exigences** : `[identifiant]#[REF]` (exemple : `togostack-cfr#SEC-03` ou `togostack-bb-identite-0.1.0#FR-14`).
- **Niveaux d'exigence** : `Doit` (obligation), `Devrait` (recommandation avec écart justifié), `Peut` (option), `Sans objet` (par décision écrite).

Pour les définitions complètes, consulter le [Glossaire](terminology-glossary.md) et le [Cadre de spécification](../architecture/specification-framework.md).
