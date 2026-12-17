# TOGOSTACK Specifications

> **Référentiel national d'architecture numérique de l'État togolais** · **Porteur :** Agence Togo Digital (ATD) · **Statut :** Travaux en cours (versions de projet non encore rendues opposables)

![Architecture en couches de la TOGOSTACK](assets/introduction-togostack.jpg)

La **TOGOSTACK** est le référentiel national d'architecture numérique de l'État togolais : un ensemble de règles publiques, de briques fonctionnelles réutilisables et de tests de conformité qui encadre la conception, l'intégration et l'acquisition des services numériques publics.

## Relation à GovStack, modularité, interopérabilité et IA

- **Relation à [GovStack](https://specs.govstack.global/)** : la TOGOSTACK reprend la démarche méthodologique de GovStack (spécifications modulaires centrées sur les fonctions plutôt que sur les produits, gabarit commun, niveaux d'exigence gradués, suites de tests publiques et bac à sable) et l'adapte au contexte national togolais : ancrage dans les plateformes existantes (`e-ID`, `RSIA`, `GNDAD`, `GouvCheck`, `Service Public`), caractère opposable visé par décret et prise en compte des contraintes locales (langues nationales, faible débit, mode hors connexion).
- **Modularité** : chaque brique décrit une capacité fonctionnelle indépendante des logiciels qui la réalisent. L'implémentation de référence figure exclusivement en section informative afin de garantir la remplaçabilité des composants (`ARC-06`, principe `P8`).
- **Interopérabilité** : les échanges entre administrations passent par la brique [Médiateur d'échange](building-blocks/information-mediator/README.md) (`togostack-bb-mediateur`) selon le contrat d'interface OpenAPI de chaque brique. Les acteurs extérieurs utilisent un point d'accès dédié sécurisé (`ARC-04`, `ARC-11`).
- **Gouvernement natif IA** : la TOGOSTACK intègre l'intelligence artificielle dès la conception via un [Contrat natif IA](ai-native/ai-native-contract.md) (`togostack-cfr-ia`) et cinq briques dédiées : toute fonction ouverte aux agents passe par un connecteur MCP avec identité déléguée, traçabilité complète et validation humaine des décisions et actions irréversibles (`IA-04`, `AGT-12`).

## Accès directs aux rubriques

| Rubrique | Objet principal | Accès |
|---|---|---|
| **01. Vue d'ensemble** | Vision, principes directeurs B2, gouvernance A2, glossaire A5, processus A3, contribution A4, décisions A7, existant A8 | [Accéder à la vue d'ensemble](overview/README.md) |
| **02. Architecture** | Architecture de référence B1, cadre B4, exigences transversales B5, profils de déploiement, données, résilience | [Accéder à l'architecture](architecture/README.md) |
| **03. Briques** | Notion de brique, modularité et catalogue des 23 briques en cinq groupes fonctionnels | [Accéder au catalogue des briques](building-blocks/README.md) |
| **04. IA native** | Principes et contrat natif IA B6, protocoles MCP et A2A, délégation, sûreté, observabilité et évaluation | [Accéder à la rubrique IA native](ai-native/README.md) |
| **05. Patrons de services** | Périmètre B11 : accessibilité, parcours types, interfaces conversationnelles et canaux multicanaux | [Accéder aux patrons de services](service-patterns/README.md) |
| **06. Cas d'usage** | Méthode D1 et six cas d'usage de référence (D2 à D7) | [Accéder aux cas d'usage](use-cases/README.md) |
| **07. Implémentations sectorielles** | Cadre d'extension B13/J1 et espaces sectoriels **Santé** et **Agriculture** | [Accéder aux implémentations sectorielles](sectoral-implementations/README.md) |
| **08. Conformité** | Cadre et niveaux de conformité, tests, interopérabilité, traçabilité et références normatives | [Accéder à la conformité](compliance/README.md) |

## Contribuer aux spécifications

Les administrations, opérateurs, éditeurs, intégrateurs et membres de la communauté peuvent commenter les textes, signaler une erreur ou proposer une modification selon les conventions et modèles de la TOGOSTACK : [Consulter le guide de contribution (A4)](overview/contributing.md).
