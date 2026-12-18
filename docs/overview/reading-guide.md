# Organisation et mode de lecture du référentiel

Le portail documentaire TOGOSTACK est organisé en huit rubriques stables, avec une page de référence par sujet et des liens croisés. Chaque document distingue sa version, son état dans le cycle de vie et la portée de ses règles.

## Les huit rubriques du référentiel

| N° | Rubrique | Contenu principal |
|---|---|---|
| 01 | [Vue d'ensemble](README.md) | Vision et doctrine du gouvernement natif IA, présentation de la TOGOSTACK, principes directeurs, gouvernance, glossaire, processus de spécification, contribution, décisions d'architecture et état des lieux de l'existant |
| 02 | [Architecture](../architecture/README.md) | Architecture de référence, architecture d'interopérabilité, cadre de spécification, exigences transversales, profils de déploiement, architecture embarquée, modèle commun de données et résilience |
| 03 | [Briques](../building-blocks/README.md) | Catalogue des 23 briques réparties en cinq groupes fonctionnels et gabarit commun à treize chapitres |
| 04 | [Natif IA](../ai-native/README.md) | Contrat natif IA, protocoles MCP et A2A, délégation d'identité, sécurité et sûreté de l'IA, supervision humaine et observabilité |
| 05 | [Patrons de services](../service-patterns/README.md) | Six règles de conception de l'interface, dix parcours types de l'usager, dialogue avec un agent IA, canaux multicanaux et langues nationales |
| 06 | [Cas d'usage](../use-cases/README.md) | Méthode commune et six cas d'usage de référence |
| 07 | [Implémentations sectorielles](../sectoral-implementations/README.md) | Principes d'extension, modèle commun des espaces de données sectoriels, Santé et Agriculture |
| 08 | [Conformité](../compliance/README.md) | Cadre et niveaux de conformité, suites de tests, traçabilité et références normatives |

## États des spécifications

Toute version d'une spécification suit les six états définis par le [Processus de spécification](specification-process.md) : `Proposition`, `Projet`, `Candidate`, `Publiée`, `Dépréciée` et `Retirée`. Seule une version `Publiée`, désignée par un acte de publication signé par le régulateur, a force opposable.

Les pages portant la mention « À venir » signalent des sujets dont la rédaction n'est pas encore ouverte.

## Conventions de citation et niveaux d'exigence

| Convention | Règle | Exemple |
|---|---|---|
| Identifiants | `togostack-[type]-[nom]` en minuscules sans accents ni noms de produits | `togostack-cadre`, `togostack-cfr`, `togostack-bb-identite` |
| Références d'exigences | `[identifiant]#[REF]` ou préfixe thématique à trois lettres | `togostack-cfr#SEC-03`, `INT-05`, `SUR-08` |
| Niveaux normatifs | En capitales dans la colonne Niveau et dans l'énoncé des seuls documents normatifs | `DOIT`, `NE DOIT PAS`, `DEVRAIT`, `NE DEVRAIT PAS`, `PEUT` |
| Statut d'application | Désigne par décision écrite une exigence qui ne s'applique pas à un périmètre donné | `SANS OBJET` |
| Vagues sur l'existant | Délai d'opposabilité pour les systèmes en production à compter de la date d'effet | `V0` (dès publication), `V1` (12 mois), `V2` (24 mois) |

Pour les définitions complètes, consulter le [Glossaire](terminology-glossary.md) et le [Cadre de spécification](../architecture/specification-framework.md).
