# Catalogue des briques

> **Statut :** projet, version 0.1, 20 décembre 2026. Proposition à arbitrer ; ne vaut pas liste adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

Le catalogue donne la liste des briques de la TOGOSTACK, leur code, leur opérateur pressenti et l'ordre dans lequel leurs fiches sont rédigées. Chaque brique dispose d'une fiche conforme au modèle de fiche ; la brique Identité (`IDN`, version 0.4) sert de référence.

## 1. Liste des briques

| Code | Brique | Ce qu'elle permet | Opérateur pressenti | Équivalent GovStack | Existant |
|---|---|---|---|---|---|
| `IDN` | [Identité](identity/README.md) | Authentifier une personne, restituer une identité fiable | ATD (TogoConnect), ANID | Identity | TogoConnect, e-ID |
| `ECH` | [Échange de données](information-mediator/README.md) | Échanger des données entre administrations, avec preuve | ATD (cellule RSIA), appui CDA | Information Mediator | RSIA |
| `SIG` | [Signature électronique](electronic-signature/README.md) | Signer, cacheter, horodater, vérifier | CDA | e-Signature | PKI gouvernementale |
| `REG` | [Registres et référentiels](digital-registries/README.md) | Disposer d'une source unique par donnée de référence | Chaque administration teneuse ; coordination [ATD] | Digital Registries | Registre de l'ANID ; autres [à recenser] |
| `DEM` | [Démarches et workflow](registration-and-workflow/README.md) | Décrire, déposer, instruire et suivre une démarche | ATD | Registration, Workflow | Plateforme des services publics |
| `PAI` | [Paiement](payments/README.md) | Encaisser et verser, sur tous les moyens de paiement | [Trésor public ou ATD] | Payments | [à recenser] |
| `NOT` | [Notification et messagerie](messaging/README.md) | Prévenir l'usager sur le canal qu'il utilise | ATD | Messaging | [à recenser] |
| `ARC` | [Archivage](electronic-archiving/README.md) | Conserver les documents et les preuves dans le temps | [à désigner], avec l'autorité nationale des archives | Aucun | [à recenser] |
| `CAT` | [Catalogue et gouvernance des données](data-catalog/README.md) | Savoir quelles données existent, qui en répond, qui y accède | [ATD] | Aucun | Aucun |
| `LAC` | [Lac et produits de données](data-platform/README.md) | Mettre à disposition des données préparées et documentées | [ATD] | Aucun | Aucun |
| `DEC` | [Décisionnel et tableaux de bord](business-intelligence/README.md) | Piloter par des indicateurs définis une seule fois | [ATD], avec l'INSEED | Aucun | [à recenser] |
| `ESP` | [Espaces sécurisés sectoriels](sectoral-spaces/README.md) | Partager les données d'un secteur entre acteurs certifiés | Ministère sectoriel, opérateur technique [ATD] | Aucun | Aucun |
| `CAG` | [Concepteur d'agents et de MCP](agent-builder/README.md) | Construire, enregistrer et superviser les agents IA | [ATD], avec le Togo AI Lab [à confirmer] | Aucun | Marché Bayes Impact en préparation |

## 2. Vue d'ensemble

```
 Canaux        Web · mobile · USSD et SMS · guichet · agents IA
               ────────────────────────────────────────────────
 Parcours      DEM démarches     PAI paiement    NOT notification
               ────────────────────────────────────────────────
 IA            CAG agents et serveurs MCP
               ────────────────────────────────────────────────
 Données       CAT catalogue   LAC produits   DEC indicateurs
               ESP espaces sectoriels (santé en premier)
               ────────────────────────────────────────────────
 Fondations    IDN identité   ECH échange   SIG signature
               REG registres  ARC archivage
               ────────────────────────────────────────────────
 Infrastructure  RSIA · PKI gouvernementale · hébergement
```

## 3. Ordre de rédaction proposé

L'ordre suit les dépendances : une fiche n'est finalisée qu'après celles dont elle dépend.

| Vague | Briques | Raison |
|---|---|---|
| 1. Fondations | `ECH`, `SIG`, `REG` | Toutes les autres briques en dépendent ; l'existant (RSIA, PKI) est documenté |
| 2. Parcours | `DEM`, `PAI`, `NOT`, `ARC` | Nécessaires aux trois services du marché Bayes Impact |
| 3. Données | `CAT`, `LAC`, `DEC`, `ESP` | À caler sur la mission Keyrus (politique nationale de la donnée) |
| 4. IA | `CAG` | S'appuie sur toutes les autres : chaque brique est exposée aux agents |

## 4. Tableau des dépendances

Lecture : la brique en ligne dépend des briques cochées.

| | IDN | ECH | SIG | REG | DEM | PAI | NOT | ARC | CAT | LAC |
|---|---|---|---|---|---|---|---|---|---|---|
| `ECH` | | | ● | ● | | | | | | |
| `SIG` | ● | | | | | | | | | |
| `REG` | ● | ● | | | | | | | | |
| `DEM` | ● | ● | ● | ● | | ● | ● | ● | | |
| `PAI` | ● | ● | | ● | | | ● | | | |
| `NOT` | ● | | | | | | | | | |
| `ARC` | ● | | ● | ● | | | | | | |
| `CAT` | ● | ● | | ● | | | | | | |
| `LAC` | | ● | | ● | | | | | ● | |
| `DEC` | ● | | | | | | | | ● | ● |
| `ESP` | ● | ● | ● | ● | | | | ● | ● | |
| `CAG` | ● | ● | | | ● | | ● | ● | ● | ● |

## 5. Ce qui n'est pas une brique

| Sujet | Traitement proposé | Raison |
|---|---|---|
| RSIA, PKI gouvernementale, hébergement | Infrastructures, citées en dépendance | Elles portent les briques ; `ECH` et `SIG` en fixent le contrat d'usage |
| Consentement | Traité dans `IDN` (connexion) et `ESP` (données sectorielles) | Une brique séparée doublerait TogoConnect |
| Architecture embarquée | Profil transversal « nœud embarqué », rédigé à partir des sections « mode contraint » des fiches | Elle traverse toutes les briques ; à transformer en brique si un matériel commun est retenu |
| Guide « Se connecter à la TOGOSTACK » | Document séparé | Étapes pratiques, hors fiche |

## 6. Points à arbitrer

| Point | Proposition |
|---|---|
| Liste et découpage | Douze briques en plus de l'Identité |
| Codes | Ceux du tableau 1 ; ils seront inscrits au socle commun après validation |
| Démarches et workflow | Une seule brique `DEM` ; GovStack en compte deux |
| Passerelle de modèles | Incluse dans `CAG` ; à détacher si elle sert d'autres usages que les agents |
| Opérateurs entre crochets | À désigner : paiement, archivage, briques de données |
| Architecture embarquée | Profil transversal, et non brique |

## Documents transversaux des briques

- [Socle commun (`v0.2`)](common-foundation.md)
- [Règles de rédaction et modèle de fiche (`v0.1`)](sheet-template.md)
