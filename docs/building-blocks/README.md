# Briques TOGOSTACK

> **Famille :** C du catalogue (`v0.2`) · **Modèle :** Gabarit B4 à 13 chapitres · **Disponibilité :** `Partielle` (2 briques documentées en version de projet ; 21 briques à venir)

## Notion de brique et modularité

Une **brique** (`togostack-bb-[nom]`) est une capacité fonctionnelle réutilisable de la TOGOSTACK, définie par ses fonctions clés, ses exigences fonctionnelles, ses interfaces de service (OpenAPI ou norme publique) et son interface pour les agents IA (connecteur MCP).

En application du principe `P8` et de l'exigence `ARC-06` :
- **la règle est séparée du produit** : les sections 1 à 11 d'une brique ne nomment aucun logiciel ;
- **l'implémentation de référence est informative** (section 12) et peut être remplacée sans modifier les briques voisines ;
- **toute brique hérite** des [Exigences transversales](../architecture/cross-cutting-requirements.md) (`togostack-cfr`) et du [Contrat natif IA](../ai-native/ai-native-contract.md) (`togostack-cfr-ia`).

> **Note sur le périmètre (21 vs 23 briques) :** la décision proposée `DA-19` et le projet `B1` mentionnent 21 briques (en fusionnant lac de données/décisionnel et en rattachant le logiciel métier aux administrations / `G9`), alors que le tableau du Catalogue `v0.2` et le présent portail recensent **23 briques** distinctes. Les 23 dossiers sont maintenus ici jusqu'à arbitrage définitif de `DA-19`. Par ailleurs, la brique GovStack *E-Marketplace* est écartée (`DA-20`), *Cloud Infrastructure* est rattachée aux profils (`B7`) et à la distribution (`G2`), et *Scheduler* est une fonction de `togostack-bb-guichet`.

## Catalogue des 23 briques par groupe fonctionnel

### 1. Identité et confiance

| Brique | Identifiant | Disponibilité | Version / État A3 | Équivalent GovStack |
|---|---|---|---|---|
| [Identité et délégation](identity/README.md) | `togostack-bb-identite` | `Documentée` | `v0.1` (`0.1.0`) · `Projet` | [Identity](https://specs.govstack.global/identity) (auth. & fédération ; e-ID pour identité fondamentale) |
| [Autorisations fines](authorization/README.md) | `togostack-bb-autorisations` | `À venir` | `Non renseigné` | Aucun |
| [Consentement](consent/README.md) | `togostack-bb-consentement` | `À venir` | `Non renseigné` | [Consent](https://specs.govstack.global/consent) |
| [Habilitation des tiers](third-party-accreditation/README.md) | `togostack-bb-habilitation` | `À venir` | `Non renseigné` | Aucun |
| [Signature électronique](electronic-signature/README.md) | `togostack-bb-signature` | `À venir` | `Non renseigné` | [E-Signature](https://specs.govstack.global/esignature) |
| [Portefeuille et attestations vérifiables](wallet/README.md) | `togostack-bb-portefeuille` | `À venir` | `Non renseigné` | [Wallet](https://specs.govstack.global/wallet) |

### 2. Interopérabilité et échanges

| Brique | Identifiant | Disponibilité | Version / État A3 | Équivalent GovStack |
|---|---|---|---|---|
| [Médiateur d’échange](information-mediator/README.md) | `togostack-bb-mediateur` | `Documentée` | `v0.1.0` · `Projet` | [Information Mediator](https://specs.govstack.global/information-mediator) (aligné `1.1.1`) |
| [Messagerie et notifications](messaging/README.md) | `togostack-bb-messagerie` | `À venir` | `Non renseigné` | [Messaging](https://specs.govstack.global/messaging) (reprise brute archivée hors publication) |

### 3. Services numériques

| Brique | Identifiant | Disponibilité | Version / État A3 | Équivalent GovStack |
|---|---|---|---|---|
| [Guichet et workflow](registration-and-workflow/README.md) | `togostack-bb-guichet` | `À venir` | `Non renseigné` | Registration, [Workflow](https://specs.govstack.global/workflow) (+ Scheduler rattaché) |
| [Paiements](payments/README.md) | `togostack-bb-paiement` | `À venir` | `Non renseigné` | [Payments](https://specs.govstack.global/payments) |
| [Bureau de travail et GED](digital-workplace/README.md) | `togostack-bb-bureau` | `À venir` | `Non renseigné` | Aucun |
| [Backend métier](business-backend/README.md) | `togostack-bb-backend` | `À venir` | `Non renseigné` | Aucun (bascule vers `G9` proposée en `DA-19`) |
| [Archivage électronique](electronic-archiving/README.md) | `togostack-bb-archivage` | `À venir` | `Non renseigné` | Aucun |

### 4. Données et décisionnel

| Brique | Identifiant | Disponibilité | Version / État A3 | Équivalent GovStack |
|---|---|---|---|---|
| [Catalogue et gouvernance des données](data-catalog/README.md) | `togostack-bb-catalogue` | `À venir` | `Non renseigné` | Aucun |
| [Registres et référentiels](digital-registries/README.md) | `togostack-bb-referentiels` | `À venir` | `Non renseigné` | [Digital Registries](https://specs.govstack.global/registries) |
| [Lac et produits de données](data-platform/README.md) | `togostack-bb-donnees` | `À venir` | `Non renseigné` | Aucun (fusion avec Décisionnel proposée en `DA-19`) |
| [Décisionnel et tableaux de bord](business-intelligence/README.md) | `togostack-bb-decisionnel` | `À venir` | `Non renseigné` | Aucun (fusion avec Lac proposée en `DA-19`) |
| [Information géographique](gis/README.md) | `togostack-bb-sig` | `À venir` | `Non renseigné` | [GIS](https://specs.govstack.global/gis) |

### 5. Intelligence artificielle

| Brique | Identifiant | Disponibilité | Version / État A3 | Équivalent GovStack |
|---|---|---|---|---|
| [Base de connaissance fédérée](knowledge-base/README.md) | `togostack-bb-connaissance` | `À venir` | `Non renseigné` | Aucun |
| [Passerelle de modèles et d’outils](ai-gateway/README.md) | `togostack-bb-passerelle` | `À venir` | `Non renseigné` | Aucun |
| [Registre des agents](agent-registry/README.md) | `togostack-bb-registre` | `À venir` | `Non renseigné` | Aucun |
| [Concepteur d’agents et de serveurs MCP](agent-builder/README.md) | `togostack-bb-concepteur` | `À venir` | `Non renseigné` | Aucun |
| [Observabilité et sûreté de l’IA](ai-observability/README.md) | `togostack-bb-surete` | `À venir` | `Non renseigné` | Aucun |

## Dépendances attestées entre briques

Les seules dépendances attestées dans les spécifications actuellement rédigées (`v0.1` / `v0.1.0`) sont les suivantes :

```mermaid
flowchart LR
    ID["togostack-bb-identite<br/>Identité et délégation"] --> REG["togostack-bb-registre<br/>Registre des agents"]
    ID --> HAB["togostack-bb-habilitation<br/>Habilitation des tiers"]
    ID --> MED["togostack-bb-mediateur<br/>Médiateur d'échange"]
    MED --> ID
    MED --> AUT["togostack-bb-autorisations<br/>Autorisations fines"]
    MED --> HAB
    MED --> CON["togostack-bb-consentement<br/>Consentement"]
    MED --> CAT["togostack-bb-catalogue<br/>Catalogue des données"]
    MED --> REF["togostack-bb-referentiels<br/>Registres et référentiels"]
    MED --> GUI["togostack-bb-guichet<br/>Guichet et workflow"]
```

- **`togostack-bb-identite`** dépend du `Registre des agents` (périmètre déclaré d'un agent IA), de l'`Habilitation des tiers` (admission d'une organisation tierce), du `Médiateur d'échange` (transport des jetons entre administrations) ainsi que des sources externes d'identité (`e-ID` / ANID et annuaires d'administration).
- **`togostack-bb-mediateur`** s'articule avec `Identité et délégation`, `Autorisations fines`, `Habilitation des tiers`, `Consentement`, `Catalogue et gouvernance des données`, `Registres et référentiels` et `Guichet et workflow`.
- Les autres briques étant au statut `À venir`, leurs graphes de dépendances complets seront établis lors de la rédaction de leurs spécifications respectives.
