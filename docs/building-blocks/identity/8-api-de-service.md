# 8. API de service

Les chemins ci-dessous décrivent le contrat cible. Ils sont à rapprocher des interfaces existantes de TogoConnect lors de la revue technique avec l'ATD.

## 8.1 Interface offerte aux services par TogoConnect

Interface OpenID Connect standard, sous mTLS.

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/.well-known/openid-configuration` | GET | Découverte de la configuration |
| `/authorize` | GET | Démarrage de l'authentification |
| `/token` | POST | Échange du code contre les jetons |
| `/userinfo` | GET | Lecture de l'identité pivot |
| `/jwks` | GET | Clés publiques de signature |
| `/logout` | GET | Déconnexion |

Paramètres attendus dans la demande d'authentification :

| Paramètre | Valeur |
|---|---|
| `response_type` | `code` |
| `scope` | `openid` et les attributs demandés |
| `acr_values` | Niveau de garantie exigé |
| `code_challenge`, `code_challenge_method` | PKCE, méthode `S256` |
| `state`, `nonce` | Valeurs aléatoires de protection |

Authentification du service auprès de `/token` : `tls_client_auth` (certificat mTLS) ou `private_key_jwt`. Les secrets partagés sont interdits.

Exemple de jeton d'identité remis au service :

```json
{
  "iss": "https://[togoconnect.gouv.tg]",
  "aud": "service-exemple",
  "sub": "8f3c1e0a-identifiant-derive",
  "tg_secteur": "justice",
  "acr": "tg:substantiel",
  "amr": ["app"],
  "auth_time": 1797696000,
  "tg_fournisseur": "anid",
  "tg_type_fournisseur": "fondationnel",
  "family_name": "…",
  "given_name": "…",
  "birthdate": "…"
}
```

## 8.2 Interface exigée des fournisseurs d'identité

Chaque fournisseur expose à TogoConnect la même interface OpenID Connect, sous mTLS : découverte, `/authorize`, `/token`, `/userinfo`, `/jwks`.

Le fournisseur restitue :

* l'identité pivot au format du chapitre 7.1 ;
* le NIU, chiffré à destination de TogoConnect, pour les fournisseurs fondationnel et dérivés ;
* le niveau de garantie atteint (`acr`) et les moyens utilisés (`amr`).

TogoConnect remplace ensuite le NIU par l'identifiant dérivé avant de répondre au service.

## 8.3 Services de vérification par le RSIA

Services exposés par l'ANID, définis dans la fiche de service e-ID du dossier RSIA (document 8).

| Service | Entrée | Sortie | Condition |
|---|---|---|---|
| `verify` | NIU et traits d'identité | Confirmé ou non confirmé | Modalité par défaut |
| `getAttributes` | NIU | Attributs limités | Convention de partage de données |

Usages dans la brique : rattachement d'un fournisseur dérivé au NIU, contrôle de l'identité pivot par TogoConnect, vérifications sans usager présent.

## 8.4 Mandats

Interface proposée, sous mTLS, réservée aux services et aux guichets habilités. Définition complète : [`openapi/mandats.openapi.yaml`](openapi/mandats.openapi.yaml).

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/mandats` | POST | Créer un mandat |
| `/mandats/{id}` | GET | Consulter un mandat |
| `/mandats/{id}` | DELETE | Révoquer un mandat |
| `/mandats?mandataire={sub}` | GET | Lister les mandats d'un mandataire |

## 8.5 Délégation aux agents

La délégation utilise l'échange de jetons standard (RFC 8693) sur le point d'accès `/token` :

| Paramètre | Valeur |
|---|---|
| `grant_type` | `urn:ietf:params:oauth:grant-type:token-exchange` |
| `subject_token` | Jeton de l'usager |
| `actor_token` | Jeton de l'agent, obtenu avec son certificat |
| `scope` | Démarche visée |

Le jeton délégué est lié au certificat de l'agent, porte une durée courte et désigne l'agent dans la revendication `act`.

## 8.6 Codes d'erreur

Les erreurs suivent le format standard d'OpenID Connect. Deux codes sont propres à la brique :

| Code | Sens |
|---|---|
| `tg_niveau_insuffisant` | Le niveau de garantie atteint est inférieur au niveau exigé |
| `tg_fournisseur_suspendu` | Le fournisseur d'identité choisi est suspendu |
