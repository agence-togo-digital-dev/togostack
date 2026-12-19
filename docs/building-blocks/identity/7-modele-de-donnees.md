# 7. Modèle de données

Le modèle est présenté selon les règles du modèle de fiche : diagramme des entités, lieu de résidence de chaque entité, puis tableaux de champs doublés d'un JSON Schema qui fait foi.

Les noms de champs suivent la convention SOC-NOM du socle commun : nom du standard quand il existe, français sinon, préfixe `tg_` pour un champ ajouté dans une structure standard.

## 7.1 Diagramme des entités

![Diagramme des entités de la brique Identité](assets/identite-modele-entites.png)

Les couleurs indiquent qui détient chaque entité. Source du diagramme : `assets/identite-modele-entites.dot` (format Graphviz) ; une version vectorielle `.svg` est fournie à côté.

Lecture des relations principales :

| Relation | Sens |
|---|---|
| Personne — Moyen d'authentification — Fournisseur d'identité | Une personne peut détenir plusieurs moyens, chacun délivré par un fournisseur. |
| Personne — Identifiant dérivé — Secteur | Une personne a un identifiant par secteur, et un seul. |
| Secteur — Service | Un service appartient à un seul secteur. |
| Personne — Authentification — Service, Fournisseur | Chaque connexion relie une personne, le fournisseur qui l'atteste et le service qui la demande. |
| Personne — Mandat — Personne | Un mandat relie un mandant et un mandataire. |
| Personne — Délégation — Agent | Une délégation autorise un agent logiciel à agir pour une personne. |
| Service, Fournisseur, Agent — Certificat | Chaque machine présente au moins un certificat de la PKI gouvernementale. |

## 7.2 Où réside chaque entité

TogoConnect ne constitue pas de registre de la population. Le tableau précise qui détient quoi.

| Entité | Détenue par | Conservée par TogoConnect |
|---|---|---|
| Personne (identité, NIU) | ANID | Non : transmise le temps de la session |
| Moyen d'authentification | Fournisseur d'identité qui l'a délivré | Non |
| Fournisseur d'identité | TogoConnect (registre des fournisseurs) | Oui |
| Service | TogoConnect (catalogue des services) | Oui |
| Secteur | ATD (nomenclature) | Oui |
| Identifiant dérivé | TogoConnect | [Recalculé à chaque connexion, ou conservé : à trancher avec l'ATD] |
| Authentification | TogoConnect | Sous forme d'entrée de journal |
| Consentement | TogoConnect | Oui |
| Mandat | TogoConnect (registre des mandats) | Oui |
| Agent | TogoConnect (registre des agents) | Oui |
| Délégation | TogoConnect | Le temps de sa validité |
| Certificat | PKI gouvernementale (CDA) | Empreinte seulement |
| Entrée de journal | TogoConnect | Oui, pendant la durée fixée |

## 7.3 Identité pivot

Schéma : [`schemas/jeton-identite.schema.json`](schemas/jeton-identite.schema.json)

| Champ | Type | Présence | Description |
|---|---|---|---|
| `sub` | chaîne | toujours | Identifiant dérivé, propre au secteur du service |
| `tg_secteur` | chaîne | toujours | Secteur pour lequel l'identifiant a été calculé |
| `family_name` | chaîne | toujours | Nom |
| `given_name` | chaîne | toujours | Prénoms |
| `birthdate` | date | toujours | Date de naissance |
| `birthplace` | chaîne | si connu | Lieu de naissance |
| `gender` | chaîne | si demandé | Sexe |
| `tg_niu` | chaîne | sous convention | NIU, transmis chiffré, aux seuls services habilités |

## 7.4 Contexte d'authentification

Schéma : [`schemas/jeton-identite.schema.json`](schemas/jeton-identite.schema.json)

| Champ | Type | Description |
|---|---|---|
| `acr` | chaîne | Niveau de garantie atteint : `[tg:faible]`, `[tg:substantiel]`, `[tg:eleve]` |
| `amr` | liste | Moyens utilisés : `otp`, `ussd`, `bio`, `app`, `cert`, `qr` |
| `auth_time` | horodatage | Date de l'authentification |
| `tg_fournisseur` | chaîne | Fournisseur d'identité utilisé |
| `tg_type_fournisseur` | chaîne | `fondationnel`, `derive` ou `externe` |
| `tg_assiste` | booléen | Authentification réalisée avec l'aide d'un agent habilité |
| `act` | objet | Personne ou agent qui agit pour le compte de la personne désignée par `sub` (RFC 8693) |

## 7.5 Mandat

Schéma : [`schemas/mandat.schema.json`](schemas/mandat.schema.json)

| Champ | Type | Description |
|---|---|---|
| `id` | chaîne | Identifiant du mandat |
| `mandant` | chaîne | Identifiant dérivé de la personne représentée |
| `mandataire` | chaîne | Identifiant dérivé de la personne qui agit |
| `objet` | liste | Services ou démarches couverts |
| `debut`, `fin` | date | Période de validité |
| `mode` | chaîne | `legal` (parent-enfant), `guichet`, `en_ligne` |
| `statut` | chaîne | `actif`, `revoque`, `expire` |

## 7.6 Service

Schéma : [`schemas/service.schema.json`](schemas/service.schema.json)

| Champ | Description |
|---|---|
| `client_id` | Identifiant du service |
| `nom`, `administration` | Désignation et organisme responsable |
| `secteur` | Secteur de rattachement, pour le calcul de l'identifiant dérivé |
| `finalite` | Finalité déclarée |
| `attributs` | Attributs demandés |
| `niveau_minimum` | Niveau de garantie exigé |
| `redirect_uris` | Adresses de retour autorisées |
| `certificat` | Empreinte du certificat mTLS |
| `convention` | Référence de la convention, si le NIU est demandé |
| `statut` | `test`, `production`, `suspendu`, `retire` |

## 7.7 Fournisseur d'identité

Schéma : [`schemas/fournisseur-identite.schema.json`](schemas/fournisseur-identite.schema.json)

| Champ | Description |
|---|---|
| `id_fournisseur` | Identifiant du fournisseur |
| `type` | `fondationnel`, `derive` ou `externe` |
| `issuer` | Adresse de l'émetteur OpenID Connect |
| `niveaux_couverts` | Niveaux de garantie admis après audit |
| `moyens_proposes` | Moyens d'authentification proposés |
| `certificat` | Empreinte du certificat mTLS |
| `statut` | `test`, `production`, `suspendu`, `retire` |

## 7.8 Agent

Schéma : [`schemas/agent.schema.json`](schemas/agent.schema.json)

| Champ | Description |
|---|---|
| `id_agent` | Identifiant de l'agent ou du serveur MCP |
| `nom` | Désignation |
| `responsable` | Administration responsable de l'agent |
| `demarches` | Démarches que l'agent est autorisé à réaliser |
| `certificat` | Empreinte du certificat mTLS |
| `statut` | `test`, `production`, `suspendu`, `retire` |

## 7.9 Entrée de journal

Schéma : [`schemas/entree-journal.schema.json`](schemas/entree-journal.schema.json)

| Champ | Description |
|---|---|
| `horodatage` | Date et heure de l'événement, en temps universel |
| `evenement` | `authentification`, `consentement`, `mandat`, `delegation`, `deconnexion` |
| `sub` | Identifiant dérivé de la personne |
| `client_id` | Service concerné |
| `tg_fournisseur`, `acr`, `amr` | Contexte d'authentification |
| `acteur` | Mandataire ou agent, le cas échéant |
| `resultat` | `succes` ou `echec` |
| `motif` | Motif de l'échec, le cas échéant |
