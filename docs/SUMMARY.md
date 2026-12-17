# Table des matières

* [TOGOSTACK Specifications](README.md)

## 01. Vue d'ensemble

* [Présentation, objet et périmètre](overview/README.md)
* [Principes directeurs (B2)](overview/guiding-principles.md)
* [Organisation et mode de lecture](overview/reading-guide.md)
* [État des lieux de l'existant (A8)](overview/existing-landscape.md)
* [Charte de gouvernance (A2)](overview/governance.md)
* [Terminologie, conventions, glossaire et acronymes (A5)](overview/terminology-glossary.md)
* [Processus de spécification (A3)](overview/specification-process.md)
* [Guide de contribution (A4)](overview/contributing.md)
* [Registre des décisions d'architecture (A7)](overview/architecture-decisions.md)
* [Historique des versions nationales](overview/version-history.md)

## 02. Architecture

* [Architecture — Introduction](architecture/README.md)
* [Architecture de référence (B1)](architecture/reference-architecture.md)
* [Architecture d'interopérabilité (B3)](architecture/interoperability.md)
* [Cadre de spécification (B4)](architecture/specification-framework.md)
* [Exigences transversales (B5)](architecture/cross-cutting-requirements.md)
* [Profils de déploiement et architecture embarquée (B7, B12)](architecture/deployment-profiles.md)
* [Architecture des données (B10, B13)](architecture/data-architecture.md)
* [Résilience et exploitation (B9)](architecture/resilience-and-operations.md)
* [Références externes GovStack et Cloud souverain](architecture/govstack-references.md)

## 03. Briques

* [Catalogue des 23 briques et modularité](building-blocks/README.md)
* Identité et confiance
  * [Identité et délégation](building-blocks/identity/README.md)
    * [1. Description](building-blocks/identity/01-description.md)
    * [2. Historique des versions](building-blocks/identity/02-version-history.md)
    * [3. Terminologie](building-blocks/identity/03-terminology.md)
    * [4. Fonctions clés](building-blocks/identity/04-key-functionalities.md)
    * [5. Exigences fonctionnelles](building-blocks/identity/05-functional-requirements.md)
    * [6. Interfaces de service](building-blocks/identity/06-service-apis.md)
    * [7. Interfaces pour les agents IA](building-blocks/identity/07-agent-interfaces.md)
    * [8. Exigences transversales spécifiques](building-blocks/identity/08-cross-cutting-requirements.md)
    * [9. Structures de données](building-blocks/identity/09-data-structures.md)
    * [10. Enchaînements](building-blocks/identity/10-workflows.md)
    * [11. Variantes par profil de déploiement](building-blocks/identity/11-deployment-profiles.md)
    * [12. Implémentation de référence](building-blocks/identity/12-reference-implementation.md)
    * [13. Tests et ressources](building-blocks/identity/13-tests-and-resources.md)
  * [Autorisations fines](building-blocks/authorization/README.md)
  * [Consentement](building-blocks/consent/README.md)
  * [Habilitation des tiers](building-blocks/third-party-accreditation/README.md)
  * [Signature électronique](building-blocks/electronic-signature/README.md)
  * [Portefeuille et attestations vérifiables](building-blocks/wallet/README.md)
* Interopérabilité et échanges
  * [Médiateur d’échange](building-blocks/information-mediator/README.md)
    * [1. Description](building-blocks/information-mediator/01-description.md)
    * [2. Historique des versions](building-blocks/information-mediator/02-version-history.md)
    * [3. Terminologie](building-blocks/information-mediator/03-terminology.md)
    * [4. Fonctions clés](building-blocks/information-mediator/04-key-functionalities.md)
    * [5. Exigences fonctionnelles](building-blocks/information-mediator/05-functional-requirements.md)
    * [6. Interfaces de service](building-blocks/information-mediator/06-service-apis.md)
    * [7. Interfaces pour les agents IA](building-blocks/information-mediator/07-agent-interfaces.md)
    * [8. Exigences transversales spécifiques](building-blocks/information-mediator/08-cross-cutting-requirements.md)
    * [9. Structures de données](building-blocks/information-mediator/09-data-structures.md)
    * [10. Enchaînements](building-blocks/information-mediator/10-workflows.md)
    * [11. Variantes par profil de déploiement](building-blocks/information-mediator/11-deployment-profiles.md)
    * [12. Implémentation de référence](building-blocks/information-mediator/12-reference-implementation.md)
    * [13. Tests et ressources](building-blocks/information-mediator/13-tests-and-resources.md)
  * [Messagerie et notifications](building-blocks/messaging/README.md)
* Services numériques
  * [Guichet et workflow](building-blocks/registration-and-workflow/README.md)
  * [Paiements](building-blocks/payments/README.md)
  * [Bureau de travail et GED](building-blocks/digital-workplace/README.md)
  * [Backend métier](building-blocks/business-backend/README.md)
  * [Archivage électronique](building-blocks/electronic-archiving/README.md)
* Données et décisionnel
  * [Catalogue et gouvernance des données](building-blocks/data-catalog/README.md)
  * [Registres et référentiels](building-blocks/digital-registries/README.md)
  * [Lac et produits de données](building-blocks/data-platform/README.md)
  * [Décisionnel et tableaux de bord](building-blocks/business-intelligence/README.md)
  * [Information géographique](building-blocks/gis/README.md)
* Intelligence artificielle
  * [Base de connaissance fédérée](building-blocks/knowledge-base/README.md)
  * [Passerelle de modèles et d’outils](building-blocks/ai-gateway/README.md)
  * [Registre des agents](building-blocks/agent-registry/README.md)
  * [Concepteur d’agents et de serveurs MCP](building-blocks/agent-builder/README.md)
  * [Observabilité et sûreté de l’IA](building-blocks/ai-observability/README.md)

## 04. IA native

* [IA native — Principes](ai-native/README.md)
* [Contrat natif IA (B6)](ai-native/ai-native-contract.md)
* [Protocoles MCP et A2A](ai-native/protocols-mcp-a2a.md)
* [Gestion du contexte, délégation et contrôle des actions](ai-native/context-and-delegation.md)
* [Supervision humaine, sécurité et sûreté de l'IA (B8)](ai-native/human-oversight-and-safety.md)
* [Observabilité, traçabilité et évaluation](ai-native/observability-and-evaluation.md)

## 05. Patrons de services

* [Patrons de services (B11)](service-patterns/README.md)
* [Principes de conception, accessibilité et inclusion](service-patterns/design-principles.md)
* [Parcours types de l'usager](service-patterns/user-journeys.md)
* [Interfaces conversationnelles](service-patterns/conversational-interfaces.md)
* [Canaux et mode hors connexion](service-patterns/channels.md)

## 06. Cas d'usage

* [Cas d'usage de référence](use-cases/README.md)
* [Méthode et gabarit des cas d'usage (D1)](use-cases/method-and-template.md)
* [Courrier administratif assisté (D2)](use-cases/assisted-administrative-mail.md)
* [Démarche d'un citoyen au guichet (D3)](use-cases/citizen-desk-request.md)
* [Assistant réglementaire interne (D4)](use-cases/internal-regulatory-assistant.md)
* [Service communal en profil Hébergé (D5)](use-cases/municipal-hosted-service.md)
* [Accueil vocal en langue nationale sur un site isolé (D6)](use-cases/offline-national-language-voice.md)
* [Dossier de santé partagé (D7)](use-cases/shared-health-record.md)

## 07. Implémentations sectorielles

* [Implémentations sectorielles](sectoral-implementations/README.md)
* [Principes d'extension sectorielle](sectoral-implementations/extension-principles.md)
* [Cadre des espaces sectoriels (B13)](sectoral-implementations/framework.md)
* [Gabarit d'extension sectorielle (J1)](sectoral-implementations/template.md)
* [Interopérabilité intersectorielle](sectoral-implementations/cross-sectoral-interoperability.md)
* [Santé](sectoral-implementations/health/README.md)
  * [Architecture sectorielle](sectoral-implementations/health/sectoral-architecture.md)
  * [Gouvernance des données](sectoral-implementations/health/data-governance.md)
  * [Registres et référentiels](sectoral-implementations/health/registries-and-referentials.md)
  * [Modèle de données](sectoral-implementations/health/data-model.md)
  * [Interfaces de service](sectoral-implementations/health/service-interfaces.md)
  * [Interopérabilité](sectoral-implementations/health/interoperability.md)
  * [Sécurité et confidentialité](sectoral-implementations/health/security-and-privacy.md)
  * [Briques mobilisées](sectoral-implementations/health/mobilized-building-blocks.md)
  * [Cas d'usage](sectoral-implementations/health/use-cases.md)
  * [Exigences spécifiques](sectoral-implementations/health/specific-requirements.md)
  * [Tests et conformité](sectoral-implementations/health/testing-and-compliance.md)
* [Agriculture](sectoral-implementations/agriculture/README.md)
  * [Architecture sectorielle](sectoral-implementations/agriculture/sectoral-architecture.md)
  * [Gouvernance des données](sectoral-implementations/agriculture/data-governance.md)
  * [Registres et référentiels](sectoral-implementations/agriculture/registries-and-referentials.md)
  * [Modèle de données](sectoral-implementations/agriculture/data-model.md)
  * [Interfaces de service](sectoral-implementations/agriculture/service-interfaces.md)
  * [Interopérabilité](sectoral-implementations/agriculture/interoperability.md)
  * [Sécurité et confidentialité](sectoral-implementations/agriculture/security-and-privacy.md)
  * [Briques mobilisées](sectoral-implementations/agriculture/mobilized-building-blocks.md)
  * [Cas d'usage](sectoral-implementations/agriculture/use-cases.md)
  * [Exigences spécifiques](sectoral-implementations/agriculture/specific-requirements.md)
  * [Tests et conformité](sectoral-implementations/agriculture/testing-and-compliance.md)

## 08. Conformité

* [Conformité — Présentation](compliance/README.md)
* [Cadre et niveaux de conformité (F1)](compliance/framework-and-levels.md)
* [Conformité des briques (F2)](compliance/building-blocks-compliance.md)
* [Conformité des profils (F3)](compliance/profiles-compliance.md)
* [Conformité des agents IA](compliance/ai-agents-compliance.md)
* [Conformité des extensions sectorielles (F10)](compliance/sectoral-compliance.md)
* [Spécifications des tests](compliance/test-specifications.md)
* [Tests d'interopérabilité](compliance/interoperability-testing.md)
* [Matrices de traçabilité](compliance/traceability-matrices.md)
* [Références normatives](compliance/normative-references.md)
