# TOGOSTACK Specifications

Référentiel national d'architecture numérique de l'État togolais, porté par l'Agence Togo Digital (ATD).

![Architecture en couches de la TOGOSTACK](assets/introduction-togostack.jpg)

La TOGOSTACK est le référentiel national d'architecture numérique de l'État togolais : des règles publiques, des briques fonctionnelles réutilisables et des tests de conformité qui encadrent la conception, l'intégration et l'acquisition des services numériques publics.

## Apports principaux

| Dimension | Ce que fixe la TOGOSTACK |
|---|---|
| Relation à [GovStack](https://specs.govstack.global/) | Reprise de la méthode modulaire, du gabarit commun, des niveaux d'exigence gradués et de la GovTech Sandbox, avec ancrage dans les plateformes togolaises, force opposable visée par décret et prise en compte du terrain (langues nationales, faible débit, mode hors connexion) |
| Modularité | Chaque brique décrit une capacité fonctionnelle et ses interfaces, indépendamment du produit qui la réalise (`ARC-06`, principe `P8`) |
| Interopérabilité | Tout échange entre administrations traverse la brique [Médiateur d'échange](building-blocks/information-mediator/README.md) (`togostack-bb-mediateur`), et les acteurs tiers accèdent par un point d'accès dédié (`ARC-04`, `ARC-11`) |
| Gouvernement natif IA | Le [Contrat natif IA](ai-native/ai-native-contract.md) (`togostack-cfr-ia`) et quatre briques d'intelligence artificielle encadrent l'action des agents IA avec identité déléguée, traces immuables et validation humaine des actions irréversibles (`IA-04`, `AGT-12`) |

## Accès directs aux rubriques

| Rubrique | Objet principal | Accès |
|---|---|---|
| 01. Vue d'ensemble | Doctrine, principes directeurs, gouvernance, glossaire, processus de spécification, contribution, décisions d'architecture, état des lieux de l'existant | [Accéder à la vue d'ensemble](overview/README.md) |
| 02. Architecture | Architecture de référence, interopérabilité, cadre de spécification, exigences transversales, profils de déploiement, modèle commun de données, résilience | [Accéder à l'architecture](architecture/README.md) |
| 03. Briques | Notion de brique, modularité et catalogue des 23 briques en cinq groupes fonctionnels | [Accéder au catalogue des briques](building-blocks/README.md) |
| 04. Natif IA | Contrat natif IA, protocoles MCP et A2A, délégation, sécurité et sûreté de l'IA, observabilité et évaluation | [Accéder à la rubrique Natif IA](ai-native/README.md) |
| 05. Patrons de services | Six règles de conception, dix parcours types, interfaces conversationnelles, canaux et langues nationales | [Accéder aux patrons de services](service-patterns/README.md) |
| 06. Cas d'usage | Méthode commune et six cas d'usage de référence | [Accéder aux cas d'usage](use-cases/README.md) |
| 07. Implémentations sectorielles | Principes d'extension, espaces de données sectoriels, Santé et Agriculture | [Accéder aux implémentations sectorielles](sectoral-implementations/README.md) |
| 08. Conformité | Cadre et niveaux de conformité, tests, interopérabilité, traçabilité et références normatives | [Accéder à la conformité](compliance/README.md) |

## Contribuer aux spécifications

Les administrations, opérateurs, éditeurs, intégrateurs et contributeurs peuvent commenter les textes, signaler une erreur ou proposer une modification selon les règles du [Guide de contribution](overview/contributing.md).
