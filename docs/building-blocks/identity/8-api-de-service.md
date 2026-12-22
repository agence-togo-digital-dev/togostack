# 8. API de service

Ce chapitre est aligné sur la documentation technique de TogoConnect transmise par l'ATD (document « GouvTG Connect », volet fournisseur d'identité). Il distingue ce qui existe, ce que la brique exige en cible, et la trajectoire pour passer de l'un à l'autre.

Le volet fournisseur de service de cette documentation n'a pas été transmis : la section 8.1 reste un contrat cible.

## 8.1 Interface offerte aux services par TogoConnect

Interface OpenID Connect standard. TogoConnect est fournisseur du point de vue des services, et client du point de vue des fournisseurs d'identité.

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
| `acr_values` | Niveau de garantie exigé : `eidas1`, `eidas2` ou `eidas3` |
| `code_challenge`, `code_challenge_method` | PKCE, méthode `S256` |
| `state`, `nonce` | Valeurs aléatoires de protection |
| `max_age`, `prompt=login` | Pour exiger une authentification récente avant un acte sensible |

Exemple de jeton d'identité remis au service :

```json
{
  "iss": "https://[togoconnect.gouv.tg]",
  "aud": "service-exemple",
  "sub": "8f3c1e0a-identifiant-derive",
  "tg_secteur": "justice",
  "acr": "eidas2",
  "amr": ["pwd", "otp"],
  "auth_time": 1797696000,
  "tg_fournisseur": "anid",
  "tg_type_fournisseur": "fondationnel",
  "family_name": "…",
  "given_name": "…",
  "birthdate": "…"
}
```

## 8.2 Interface exigée des fournisseurs d'identité

### Points d'accès existants

Chemins documentés par l'ATD. Un fournisseur qui publie le document de découverte peut utiliser d'autres chemins.

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `<FI>/user/authorize` | GET, redirection | Authentification de l'usager |
| `<FI>/user/token` | POST | Remise du jeton d'accès et du jeton d'identité |
| `<FI>/api/user?schema=openid` | GET | Lecture de l'identité de l'usager |
| `<FI>/end_session_endpoint` | GET, redirection | Déconnexion |
| `<FI>/.well-known/openid-configuration` | GET | Découverte ; facultative aujourd'hui, obligatoire en cible |
| Adresse d'état | GET | Test de disponibilité du fournisseur |

Adresse de retour de TogoConnect en environnement d'intégration : `https://auth.sandbox.gouv.tg/oidc_callback`.

### Périmètres demandés par TogoConnect

| Périmètre | Aujourd'hui | Cible |
|---|---|---|
| `openid` | Obligatoire | Obligatoire |
| `profile` | Obligatoire | Obligatoire |
| `email` | Obligatoire | Facultatif : une partie des usagers n'a pas d'adresse électronique |
| `phone` | Facultatif | Facultatif |
| `address` | Facultatif | Facultatif |

### Ce que le fournisseur restitue

* l'identité pivot au format du chapitre 7.3 ;
* le NIU, chiffré à destination de TogoConnect, pour les fournisseurs fondationnel et dérivés ;
* le niveau de garantie atteint dans `acr` (`eidas1`, `eidas2`, `eidas3`) et les facteurs utilisés dans `amr` ;
* la date de l'authentification dans `auth_time`.

TogoConnect remplace ensuite l'identifiant du fournisseur par l'identifiant dérivé par secteur avant de répondre au service.

### Erreurs

Le fournisseur renvoie ses erreurs à l'adresse de retour de TogoConnect, au format prévu par OpenID Connect.

## 8.3 Services de vérification par le RSIA

Services exposés par l'ANID, définis dans la fiche de service e-ID du dossier RSIA (document 8).

| Service | Entrée | Sortie | Condition |
|---|---|---|---|
| `verify` | NIU et traits d'identité | Confirmé ou non confirmé | Modalité par défaut |
| `getAttributes` | NIU | Attributs limités | Convention de partage de données |

Usages dans la brique : rattachement d'un fournisseur dérivé au NIU, contrôle de l'identité pivot par TogoConnect, vérifications sans usager présent.

## 8.4 Mandats

Interface proposée, sous mTLS, réservée aux services et aux guichets habilités. Définition complète : `openapi/identite.openapi.yaml` *(à joindre)*.

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/mandats` | POST | Créer un mandat |
| `/mandats/{id}` | GET | Consulter un mandat |
| `/mandats/{id}` | DELETE | Révoquer un mandat |
| `/mandats?mandataire={sub}` | GET | Lister les mandats d'un mandataire, y compris pour une personne morale |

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

Les erreurs suivent le format standard d'OpenID Connect. Six codes sont propres à la brique :

| Code | Sens |
|---|---|
| `tg_niveau_insuffisant` | Le niveau de garantie atteint est inférieur au niveau exigé |
| `tg_fournisseur_suspendu` | Le fournisseur d'identité choisi est suspendu |
| `tg_correspondance_non_autorisee` | La convention du service ne couvre pas ce couple de secteurs ou cette finalité |
| `tg_plafond_depasse` | Le nombre d'identifiants demandés dépasse le plafond de la convention |
| `tg_tache_non_declaree` | L'agent demande un jeton propre pour une tâche absente de son enregistrement |
| `tg_mandat_invalide` | Le mandat est expiré, révoqué ou ne couvre pas la démarche |

## 8.7 Écarts entre l'existant et la cible

Relevés à la lecture de la documentation de l'ATD. Ils sont à confirmer avec elle, la documentation pouvant être en retard sur le système en service.

| Sujet | Existant documenté | Cible de la brique | Enjeu |
|---|---|---|---|
| Authentification des machines | Identifiant et secret partagé (`client_secret`) | Certificat (mTLS) ou clé privée ; aucun secret partagé, migration datée (IDN-TRA-04) | Un secret partagé peut être copié ; il ne prouve pas quelle machine appelle |
| Signature du jeton d'identité | HS256, avec le secret partagé | Signature asymétrique (RS256, PS256 ou ES256), clés publiées | Avec HS256, quiconque détient le secret peut fabriquer un jeton valide |
| Remise des secrets | Envoi par courrier électronique lors de l'inscription | Canal sécurisé ; à terme, plus de secret à échanger | Un secret envoyé par courriel doit être considéré comme exposé |
| PKCE | Non mentionné | Obligatoire | Protège le code d'autorisation contre l'interception |
| Découverte et clés publiques | Découverte facultative ; pas de point d'accès de clés | Obligatoires | Permet la rotation des clés sans intervention manuelle |
| Mention du mTLS | Absente de la documentation | Obligatoire entre serveurs | À confirmer : le mTLS est annoncé en service |
| Noms des attributs | Présentés en français (`nom_de_famille`, `date_naissance`) | Noms du standard (`family_name`, `birthdate`) | À vérifier : s'agit-il des noms réellement transmis, ou d'une traduction de la documentation ? |
| Adresse électronique | Obligatoire | Facultative | Inclusion des usagers sans adresse électronique |
| Identifiant de l'usager | `sub` fourni par le fournisseur d'identité | Identifiant dérivé par secteur, calculé par TogoConnect à partir du NIU | Dédoublonnage entre fournisseurs et protection du NIU |
| NIU | Non mentionné | Restitué chiffré à TogoConnect | Condition de l'identité pivot unique |
| Facteurs d'authentification | `acr` seul | `acr`, `amr` et `auth_time` | Permet au service de vérifier comment et quand l'usager s'est authentifié |
| Parcours de l'usager | Centré sur le compte et le mot de passe | Parcours sans mot de passe possibles (USSD, carte e-ID, guichet) | Adaptation aux usagers sans compte en ligne |
| Jeton de rafraîchissement | Émis, non utilisé | Non émis | Un jeton inutile est un risque inutile |
| Nom | « GouvTG Connect » | « TogoConnect » | Un seul nom dans tous les documents |

## 8.8 Trajectoire de mise à niveau

| Palier | Contenu | Effet sur les fournisseurs et services déjà raccordés |
|---|---|---|
| **1. Sans rupture** | PKCE, découverte et clés publiques, restitution de `amr` et `auth_time`, canal sécurisé pour les secrets, adresse électronique facultative | Aucun ou mineur |
| **2. Durcissement** | Signature asymétrique des jetons, authentification des machines par certificat ou clé privée, mTLS généralisé | Évolution à planifier, avec une période de double fonctionnement |
| **3. Extension** | NIU chiffré et identifiant dérivé par secteur, correspondance entre secteurs, mandats et personnes morales, délégation aux agents, jetons propres des agents IA sans usager | Nouvelles fonctions |

Les nouveaux raccordements appliquent la cible dès le palier 2. Les raccordements existants disposent d'un délai de mise en conformité [à fixer par l'ATD]. Pour le secret partagé, la date limite est celle d'IDN-TRA-04.

## 8.9 Correspondance entre secteurs

Interface proposée, sous mTLS, réservée aux services dont la convention prévoit une correspondance. Définition complète : `openapi/identite.openapi.yaml` *(à joindre)*.

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/correspondances` | POST | Traduire un ou plusieurs identifiants dérivés d'un secteur vers un autre |

Exemple de demande, puis de réponse :

```json
{
  "secteur_source": "sante",
  "secteur_cible": "notification",
  "finalite": "envoi_message",
  "reference": "MSG-2026-000412",
  "subs": ["A12"]
}
```

```json
{
  "secteur_cible": "notification",
  "correspondances": [
    { "sub_source": "A12", "resultat": "trouve", "sub_cible": "N58" }
  ]
}
```

Les identifiants de l'exemple sont raccourcis pour la lecture.

## 8.10 Jeton propre d'un agent IA sans usager

L'agent obtient son jeton sur le point d'accès `/token`, par le flux standard entre machines (RFC 6749, section 4.4) :

| Paramètre | Valeur |
|---|---|
| `grant_type` | `client_credentials` |
| `client_id` | Identifiant de l'agent |
| `scope` | Code de la tâche déclarée |

L'agent s'authentifie par son certificat, auquel le jeton est lié (RFC 8705). Le contenu du jeton est décrit au chapitre 7.12.

## 8.11 Outils MCP

Outils que le serveur MCP de la brique propose aux agents IA. Les niveaux sont ceux de la brique Concepteur d'agents et de MCP.

| Outil | Rôle | Niveau | Jeton |
|---|---|---|---|
| `lire_mon_identite` | Lire l'identité pivot de l'usager, dans la limite des attributs autorisés | `lecture` | Délégué |
| `lister_mes_connexions` | Lire l'historique des connexions de l'usager | `lecture` | Délégué |
| `lister_mes_mandats` | Lire les mandats donnés ou reçus par l'usager | `lecture` | Délégué |
| `preparer_mandat` | Préparer un mandat, que l'usager confirme lui-même dans TogoConnect | `acte_a_fort_enjeu` | Délégué |
| `lister_services` | Lire la liste publique des services raccordés et leur niveau de garantie | `lecture` | Délégué ou propre |

Ne sont pas exposés aux agents IA : la correspondance entre secteurs, la révocation ou l'ajout d'un moyen d'authentification, la récupération d'accès, l'enregistrement d'un agent.
