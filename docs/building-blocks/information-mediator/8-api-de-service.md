# 8. API de service

## 8.1 Interfaces offertes

**Interfaces du standard**

| Interface | Rôle |
|---|---|
| Protocole de message X-Road pour REST | Appel d'un service ; standard cité, non redécrit |
| Métaservices X-Road (`listClients`, `listMethods`, `allowedMethods`, `getOpenAPI`) | Découverte technique |

Usage des en-têtes du protocole :

| En-tête | Usage dans la TOGOSTACK |
|---|---|
| `X-Road-Client` | Sous-système qui appelle ; le fournisseur y rattache le droit d'accès |
| `X-Road-Id` | Identifiant unique de la demande ; un rejeu garde le même (ECH-CTR-02) |
| `X-Road-UserId` | Agent public ou agent IA à l'origine de la demande (ECH-IDN-06) |
| `X-Road-Issue` | Référence du dossier qui motive la demande |

**Catalogue et conventions**, offerts par la cellule RSIA

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/catalogue/services` | GET | Rechercher dans le catalogue |
| `/catalogue/services` | POST | Proposer une fiche de service ou une nouvelle version |
| `/catalogue/services/{id_service}` | GET | Lire une fiche de service |
| `/conventions` | GET, POST | Lister ses conventions, en déclarer une |
| `/conventions/{id_convention}` | GET, PUT | Lire une référence de convention, la mettre à jour |

**Événements**, offerts par chaque fournisseur qui en publie, à travers le RSIA

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/abonnements` | GET, POST | Lister ses abonnements, s'abonner |
| `/abonnements/{id}` | GET, DELETE | Lire un abonnement, se désabonner |
| `/evenements` | GET | Rattraper les événements manqués depuis une date |

Le protocole X-Road pour REST ne transporte que des demandes suivies d'une réponse. L'envoi d'un événement est donc un appel ordinaire : le fournisseur appelle l'abonné, et la réponse vaut accusé de réception.

Définition complète : `openapi/echange.openapi.yaml` *(à joindre)*.

Exemple : la caisse de retraite s'abonne aux clôtures de deux dossiers qu'elle connaît. Les références sont raccourcies.

```json
{
  "id_droit": "DR-2026-0147",
  "references": ["R81", "R94"],
  "types": ["cloture"]
}
```

Un décès est enregistré. Elle reçoit :

```json
{
  "id_evenement": "7d0c1f8e-52a4-4d1b-8f36-0b9e6c2a7715",
  "registre": "etat-civil",
  "type": "cloture",
  "reference": "R94",
  "date_effet": "2026-12-20",
  "horodatage": "2026-12-22T09:41:07Z"
}
```

L'événement ne dit ni le nom de la personne, ni la cause de la clôture.

## 8.2 Interfaces exigées

* Du fournisseur : une interface REST décrite en OpenAPI et une adresse d'état.
* De l'abonné : un service `POST /evenements`, qui répond `204` une fois l'événement enregistré. L'abonné en ouvre l'accès au fournisseur, au titre de la même convention.
* De la brique Identité : `/correspondances`, et les clés publiques qui permettent de vérifier les jetons.
* De la brique Signature électronique : `/horodatages`.

## 8.3 Codes d'erreur

Les erreurs du réseau sont celles du protocole X-Road, signalées par l'en-tête `X-Road-Error`. Codes propres :

| Code | Sens |
|---|---|
| `tg_convention_absente` | Aucune convention en vigueur ne couvre cette demande |
| `tg_droit_expire` | Le droit d'accès est expiré, suspendu ou retiré |
| `tg_finalite_non_autorisee` | La finalité n'est pas celle de la convention, ou l'accès n'est pas ouvert aux agents IA |
| `tg_plafond_depasse` | Le plafond de la convention est atteint |
| `tg_correspondance_non_autorisee` | La correspondance entre les deux secteurs n'est pas prévue (code de la brique Identité) |
| `tg_jeton_invalide` | Le jeton est expiré, hors de sa portée, ou délivré à un autre sous-système |
| `tg_service_inconnu` | Le service n'existe pas au catalogue, ou il est retiré |
| `tg_fiche_incomplete` | La fiche de service ou la convention ne respecte pas son schéma |
| `tg_type_evenement_inconnu` | Le type demandé n'est pas publié, ou le droit d'accès ne l'ouvre pas |
| `tg_reference_inconnue` | Une des références n'est pas connue du fournisseur |
| `tg_abonnement_inconnu` | Aucun abonnement de l'appelant ne correspond |

## 8.4 Outils MCP

Outils que le serveur MCP de la brique propose aux agents IA. Les niveaux sont ceux de la brique Concepteur d'agents et de MCP.

| Outil | Rôle | Niveau | Jeton |
|---|---|---|---|
| `chercher_service` | Chercher un service au catalogue | `lecture` | Délégué ou propre |
| `lire_fiche_service` | Lire une fiche de service et son interface | `lecture` | Délégué ou propre |
| `verifier_convention` | Dire si une convention en vigueur couvre un service pour un sous-système | `lecture` | Délégué ou propre |
| `preparer_demande_convention` | Préparer une demande de convention, qu'un agent public relit et envoie | `ecriture` | Délégué ou propre |

Aucun outil ne permet d'appeler un service quelconque du RSIA : un agent IA passe par les outils de la brique concernée. Ne sont pas non plus exposés : la signature d'une convention, l'ouverture d'un droit d'accès et les abonnements.
