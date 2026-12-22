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
| Personne morale — Mandat — Personne | Une personne morale est représentée par une personne physique, en vertu d'un mandat. |
| Personne — Délégation — Agent | Une délégation autorise un agent logiciel à agir pour une personne. |
| Agent — Tâche | Un agent IA sans usager n'exécute que les tâches déclarées à son enregistrement. |
| Service — Correspondance — Identifiant dérivé | Une correspondance relie deux identifiants d'une même personne, à la demande d'un service autorisé. |
| Service, Fournisseur, Agent — Certificat | Chaque machine présente au moins un certificat de la PKI gouvernementale. |

## 7.2 Où réside chaque entité

TogoConnect ne constitue pas de registre de la population. Le tableau précise qui détient quoi.

| Entité | Détenue par | Conservée par TogoConnect |
|---|---|---|
| Personne (identité, NIU) | ANID | Non : transmise le temps de la session |
| Personne morale | Registre des entreprises | Non : lue par le RSIA ; seule sa référence figure au mandat |
| Moyen d'authentification | Fournisseur d'identité qui l'a délivré | Non |
| Fournisseur d'identité | TogoConnect (registre des fournisseurs) | Oui |
| Service | TogoConnect (catalogue des services) | Oui |
| Secteur | ATD (nomenclature) | Oui |
| Identifiant dérivé | TogoConnect | [Recalculé à chaque connexion, ou conservé : à trancher avec l'ATD ; la correspondance entre secteurs pèse sur ce choix, voir 11.4] |
| Correspondance | TogoConnect | Non : traduite à la demande ; seule la demande est inscrite au journal |
| Authentification | TogoConnect | Sous forme d'entrée de journal |
| Consentement | TogoConnect | Oui |
| Mandat | TogoConnect (registre des mandats) | Oui |
| Agent, tâche | TogoConnect (registre des agents) | Oui |
| Délégation, jeton propre | TogoConnect | Le temps de sa validité |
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

| Champ | Type | Présence | Description |
|---|---|---|---|
| `acr` | chaîne | toujours | Niveau de garantie atteint : `eidas1` (faible), `eidas2` (substantiel), `eidas3` (élevé) |
| `amr` | liste | toujours | Facteurs utilisés : `pwd` (mot de passe), `otp`, `ussd`, `bio`, `app`, `cert`, `qr`, `cle` (clé de sécurité) |
| `auth_time` | horodatage | toujours | Date de l'authentification |
| `tg_fournisseur` | chaîne | toujours | Fournisseur d'identité utilisé |
| `tg_type_fournisseur` | chaîne | toujours | `fondationnel`, `derive` ou `externe` |
| `tg_assiste` | booléen | si assistée | Authentification réalisée avec l'aide d'un agent habilité |
| `act` | objet | si une autre personne ou un agent agit | Personne ou agent qui agit pour le compte de la personne désignée par `sub` (RFC 8693) |
| `tg_organisation` | objet | si la personne agit pour une personne morale | Personne morale représentée par la personne désignée par `sub` : `identifiant`, `denomination`, `qualite` (`representant_legal`, `delegataire`), `mandat` |

## 7.5 Mandat

Schéma : [`schemas/mandat.schema.json`](schemas/mandat.schema.json)

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id` | chaîne | toujours | Identifiant du mandat |
| `type_mandant` | chaîne | toujours | `personne` ou `personne_morale` |
| `mandant` | chaîne | toujours | Identifiant dérivé de la personne représentée, ou identifiant de la personne morale au registre des entreprises |
| `mandataire` | chaîne | toujours | Identifiant dérivé de la personne qui agit |
| `objet` | liste | toujours | Services ou démarches couverts |
| `debut` | date | toujours | Début de validité |
| `fin` | date | toujours, sauf mode `registre` | Fin de validité ; en mode `registre`, le mandat dure tant que le registre confirme la qualité |
| `mode` | chaîne | toujours | `legal` (parent-enfant), `guichet`, `en_ligne`, `registre` (représentant légal lu au registre des entreprises) |
| `statut` | chaîne | toujours | `actif`, `revoque`, `expire` |

## 7.6 Service

Schéma : [`schemas/service.schema.json`](schemas/service.schema.json)

| Champ | Type | Présence | Description |
|---|---|---|---|
| `client_id` | chaîne | toujours | Identifiant du service |
| `nom` | chaîne | toujours | Désignation |
| `administration` | chaîne | toujours | Organisme responsable |
| `secteur` | chaîne | toujours | Secteur de rattachement, pour le calcul de l'identifiant dérivé |
| `finalite` | chaîne | toujours | Finalité déclarée |
| `attributs` | liste | toujours | Attributs demandés |
| `niveau_minimum` | chaîne | toujours | Niveau de garantie exigé |
| `redirect_uris` | liste | toujours | Adresses de retour autorisées |
| `certificat` | chaîne | toujours | Empreinte du certificat mTLS |
| `convention` | chaîne | si le NIU ou une correspondance est demandé | Référence de la convention |
| `correspondances` | liste | si une correspondance est autorisée | Couples de secteurs autorisés : `secteur_source`, `secteur_cible`, `finalite` |
| `statut` | chaîne | toujours | `test`, `production`, `suspendu`, `retire` |

## 7.7 Fournisseur d'identité

Schéma : [`schemas/fournisseur-identite.schema.json`](schemas/fournisseur-identite.schema.json)

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_fournisseur` | chaîne | toujours | Identifiant du fournisseur |
| `nom` | chaîne | toujours | Désignation |
| `type` | chaîne | toujours | `fondationnel`, `derive` ou `externe` |
| `issuer` | adresse | toujours | Adresse de l'émetteur OpenID Connect |
| `niveaux_couverts` | liste | toujours | Niveaux de garantie admis après audit |
| `moyens_proposes` | liste | toujours | Moyens d'authentification proposés |
| `certificat` | chaîne | toujours | Empreinte du certificat mTLS |
| `statut` | chaîne | toujours | `test`, `production`, `suspendu`, `retire` |

## 7.8 Agent

Schéma : [`schemas/agent.schema.json`](schemas/agent.schema.json)

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_agent` | chaîne | toujours | Identifiant de l'agent ou du serveur MCP |
| `nom` | chaîne | toujours | Désignation |
| `responsable` | chaîne | toujours | Administration responsable de l'agent |
| `superviseur` | chaîne | si l'agent agit sans usager | Fonction désignée pour suivre l'agent et le suspendre |
| `modes` | liste | toujours | `avec_usager`, `sans_usager` |
| `demarches` | liste | si l'agent agit avec un usager | Démarches que l'agent est autorisé à réaliser |
| `taches` | liste | si l'agent agit sans usager | Tâches autorisées : `code`, `finalite`, `donnees`, `secteur` |
| `certificat` | chaîne | toujours | Empreinte du certificat mTLS |
| `statut` | chaîne | toujours | `test`, `production`, `suspendu`, `retire` |

## 7.9 Entrée de journal

Schéma : [`schemas/entree-journal.schema.json`](schemas/entree-journal.schema.json)

| Champ | Type | Présence | Description |
|---|---|---|---|
| `horodatage` | horodatage | toujours | Date et heure de l'événement, en temps universel |
| `evenement` | chaîne | toujours | `authentification`, `consentement`, `mandat`, `delegation`, `deconnexion`, `correspondance`, `jeton_agent` |
| `sub` | chaîne | sauf `jeton_agent` | Identifiant dérivé de la personne |
| `client_id` | chaîne | si un service est concerné | Service concerné, ou service qui demande une correspondance |
| `tg_fournisseur` | chaîne | pour une authentification | Fournisseur d'identité utilisé |
| `acr` | chaîne | pour une authentification | Niveau de garantie atteint |
| `amr` | liste | pour une authentification | Facteurs utilisés |
| `acteur` | chaîne | si un mandataire ou un agent agit | Mandataire ou agent |
| `organisation` | chaîne | si une personne morale est représentée | Identifiant de la personne morale au registre des entreprises |
| `responsable` | chaîne | pour `jeton_agent` | Administration responsable de l'agent |
| `tache` | chaîne | pour `jeton_agent` | Tâche pour laquelle l'agent a reçu son jeton |
| `secteur_source` | chaîne | pour `correspondance` | Secteur de l'identifiant connu |
| `secteur_cible` | chaîne | pour `correspondance` | Secteur de l'identifiant demandé |
| `finalite` | chaîne | pour `correspondance` | Finalité déclarée |
| `reference` | chaîne | pour `correspondance` | Référence de l'opération : dossier, message ou paiement |
| `resultat` | chaîne | toujours | `succes` ou `echec` |
| `motif` | chaîne | en cas d'échec | Motif de l'échec |

## 7.10 Demande de correspondance

Schéma : `schemas/correspondance-demande.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `secteur_source` | chaîne | toujours | Secteur des identifiants connus |
| `secteur_cible` | chaîne | toujours | Secteur des identifiants demandés |
| `finalite` | chaîne | toujours | Finalité, parmi celles que la convention autorise |
| `reference` | chaîne | toujours | Référence de l'opération : dossier, message ou paiement |
| `subs` | liste | toujours | Identifiants dérivés à traduire |

## 7.11 Réponse de correspondance

Schéma : `schemas/correspondance-reponse.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `secteur_cible` | chaîne | toujours | Secteur des identifiants remis |
| `correspondances` | liste | toujours | Un élément par identifiant demandé : `sub_source`, `resultat` (`trouve`, `inconnu`), `sub_cible` si trouvé |

## 7.12 Jeton propre d'un agent IA

Schéma : `schemas/jeton-agent.schema.json` *(à joindre)*

Ce jeton ne contient ni niveau de garantie, ni attribut d'identité, ni revendication `act` : aucune personne n'est représentée.

| Champ | Type | Présence | Description |
|---|---|---|---|
| `iss` | chaîne | toujours | Émetteur : TogoConnect |
| `aud` | chaîne | toujours | Service ou serveur MCP destinataire |
| `sub` | chaîne | toujours | Identifiant de l'agent (`id_agent`), et non celui d'une personne |
| `tg_tache` | chaîne | toujours | Code de la tâche déclarée |
| `tg_responsable` | chaîne | toujours | Administration responsable |
| `tg_secteur` | chaîne | toujours | Secteur de l'administration responsable |
| `exp` | horodatage | toujours | Fin de validité |
| `cnf` | objet | toujours | Empreinte du certificat auquel le jeton est lié (RFC 8705) |
