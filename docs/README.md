# TOGOSTACK Specifications

Référentiel national d'architecture numérique de l'État togolais, porté par l'Agence Togo Digital (ATD).

![Architecture en couches de la TOGOSTACK](assets/introduction-togostack.jpg)

La TOGOSTACK est le référentiel national d'architecture numérique de l'État togolais : des règles publiques, des briques fonctionnelles réutilisables et des contrats d'interface ouverts encadrant la conception et l'interopérabilité des services numériques publics.

## Briques validées et documents transversaux

| Document ou groupe | Contenu | Accès |
|---|---|---|
| Catalogue des briques | Liste des 13 briques (`IDN`, `ECH`, `SIG`, `REG`, `DEM`, `PAI`, `NOT`, `ARC`, `CAT`, `LAC`, `DEC`, `ESP`, `CAG`), dépendances et ordre de rédaction | [Catalogue des briques](building-blocks/README.md) |
| Socle commun | Exigences transversales communes à toutes les briques (`SOC-SEC`, `SOC-AUT`, `SOC-DON`, `SOC-JRN`, `SOC-DSP`, `SOC-INC`, `SOC-STD`, `SOC-NOM`, `SOC-IA`, `SOC-CTR`) | [Socle commun](building-blocks/common-foundation.md) |
| Règles de rédaction et modèle de fiche | Plan obligatoire en 12 chapitres et gabarit vierge des fiches de briques | [Modèle de fiche](building-blocks/sheet-template.md) |
| Fondations | Identité (`IDN`), Échange de données (`ECH`), Signature électronique (`SIG`), Registres et référentiels (`REG`), Archivage (`ARC`) | [Identité](building-blocks/identity/README.md) · [Échange](building-blocks/information-mediator/README.md) · [Signature](building-blocks/electronic-signature/README.md) · [Registres](building-blocks/digital-registries/README.md) · [Archivage](building-blocks/electronic-archiving/README.md) |
| Parcours | Démarches et workflow (`DEM`), Paiement (`PAI`), Notification et messagerie (`NOT`) | [Démarches](building-blocks/registration-and-workflow/README.md) · [Paiement](building-blocks/payments/README.md) · [Notification](building-blocks/messaging/README.md) |
| Données et espaces | Catalogue (`CAT`), Lac (`LAC`), Décisionnel (`DEC`), Espaces sécurisés sectoriels (`ESP`) | [Catalogue](building-blocks/data-catalog/README.md) · [Lac](building-blocks/data-platform/README.md) · [Décisionnel](building-blocks/business-intelligence/README.md) · [Espaces sectoriels](building-blocks/sectoral-spaces/README.md) |
| Intelligence artificielle | Concepteur d'agents IA et de serveurs MCP (`CAG`) | [Concepteur d'agents et de MCP](building-blocks/agent-builder/README.md) |

<!-- Autres rubriques du référentiel commentées dans la table des matières :
- overview/README.md (01. Vue d'ensemble)
- architecture/README.md (02. Architecture)
- ai-native/README.md (04. Natif IA)
- service-patterns/README.md (05. Patrons de services)
- use-cases/README.md (06. Cas d'usage)
- sectoral-implementations/README.md (07. Implémentations sectorielles)
- compliance/README.md (08. Conformité)
-->
