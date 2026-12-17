# Guide de contribution (A4)

> **Identifiant :** `togostack-contribuer` · **Livrable :** A4 du catalogue · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` (rédigé le 14 décembre 2026 ; non validé) · **Disponibilité :** `Documentée`

## En bref

Toute personne peut contribuer à la TOGOSTACK : commenter une spécification, signaler une erreur, déposer une demande de modification ou proposer une nouvelle spécification. Une contribution recevable respecte trois règles : un seul changement par demande, la référence exacte de ce qu'elle modifie et l'effet attendu sur la version.

Ce guide applique les règles du [Cadre de spécification (B4)](../architecture/specification-framework.md), de la [Charte de gouvernance (A2)](governance.md) et du [Processus de spécification (A3)](specification-process.md).

## Qui peut contribuer et sous quelles formes (`CTB-01` à `CTB-03`)

| Contribution | Qui peut la faire | Ce qu'elle produit | Qui y donne suite |
|---|---|---|---|
| **Commentaire** | Toute personne | Avis tracé et réponse écrite publique | Groupe de travail |
| **Signalement d'erreur** | Toute personne | Version corrective | Rapporteur du groupe |
| **Demande de modification** | Tout contributeur identifié | Nouvelle version mineure ou majeure | Groupe de travail puis instance compétente |
| **Proposition de spécification** | Administration, opérateur, groupe de travail | Spécification à l'état `Proposition` | Comité d'architecture |
| **Rédaction d'un projet** | Membres du groupe de travail | Versions `0.x` à l'état `Projet` | Groupe de travail sous conduite du rapporteur |

Les éditeurs, intégrateurs et prestataires peuvent être membres d'un groupe de travail après déclaration d'intérêts (`GOV-06`), sans siéger au comité d'architecture (`GOV-05`).

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `CTB-01` | Doit | Toute contribution, hors commentaire, indique l'organisation du contributeur et son rôle ; aucune demande anonyme n'est instruite | Revue | Nouveau |
| `CTB-02` | Doit | Un contributeur qui travaille pour un éditeur, un intégrateur ou un prestataire le déclare dans sa contribution | Revue | Charte, `GOV-06` |
| `CTB-03` | Doit | Toute contribution respecte les règles de conduite de la TOGOSTACK : courtoisie, argument sur le fond, aucune publicité pour un produit | Revue | GovStack |

## Parcours d'une demande de modification (`CTB-04` à `CTB-08`)

1. **Vérifier** qu'une demande semblable n'existe pas déjà.
2. **Déposer** dans le dépôt de référence `G1` avec le modèle ci-dessous (ou, avant ouverture du dépôt, auprès du secrétariat à la Gouvernance digitale de l'ATD). Titre de demande de fusion : par exemple `DM-bb-identite-0007 – FR-18 devient obligatoire`.
3. **Enregistrer** : attribution de référence `DM-[spécification]-[numéro]` et revue de forme par le secrétariat.
4. **Instruire** par le groupe de travail (impact sur la version et les tests).
5. **Relire** selon [A3](specification-process.md) (consultation publique pour majeure/mineure, testabilité par la cellule de conformité, avis ANCy/ANID/IPDCP si concernées).
6. **Décider** par l'instance compétente (`Accepté`, `Accepté en partie`, `Refusé`, `Reporté`, `Hors champ`).
7. **Intégrer** dans une nouvelle version, les notes de version et, le cas échéant, le [Registre des décisions (A7)](architecture-decisions.md).

> **Faille de sécurité :** ne rien publier dans un espace public (`CTB-07`). Saisir confidentiellement le secrétariat de la TOGOSTACK et l'ANCy.

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `CTB-04` | Doit | Une demande de modification porte sur un seul changement ; deux changements indépendants font deux demandes | Revue | GovStack |
| `CTB-05` | Doit | Une demande de fusion cite dans son titre la référence de la demande qu'elle met en œuvre | Revue | GovStack |
| `CTB-06` | Doit | Toute demande reçoit une décision écrite et motivée, y compris en cas de refus ou de report | Revue | GovStack |
| `CTB-07` | Doit | Une faille de sécurité n'est jamais signalée dans un espace public ; elle est adressée au secrétariat de la TOGOSTACK | Audit | Nouveau |
| `CTB-08` | Doit | Aucune contribution ne contient de données personnelles réelles, de secret ni d'information classée ; les exemples utilisent des données fictives | Revue | Nouveau |

## Modèles prêts à copier

### Demande de modification

| Rubrique | Ce qu'on y écrit |
|---|---|
| Référence | `DM-[nom de la spécification]-[numéro d'ordre]` (attribuée à l'enregistrement) |
| Titre | Changement en une ligne commençant par la référence visée |
| Demandeur | Organisation, rôle, contact, déclaration d'intérêts |
| Spécification visée | Identifiant et version exacts (ex. `togostack-bb-identite 0.1.0`) |
| Éléments touchés | Références complètes (`togostack-bb-identite-0.1.0#FR-18`, section, interface) |
| Type de changement | Correctif, ajout, modification, retrait, dérogation de portée |
| Motif | Problème constaté et preuve (incident, test, loi, retour usagers) |
| Texte proposé | Rédaction actuelle et rédaction proposée côte à côte |
| Effet sur la version | Correctif, mineur ou majeur + note de migration si majeur |
| Effet sur la conformité | Tests à créer, modifier ou retirer |
| Effet sur l'existant | Systèmes en production touchés (selon `A8`) et vague proposée |
| Liens | Autres demandes, fiches `DA-nn`, page GovStack correspondante |
| Licence | « J'accepte que cette contribution soit publiée sous la licence de la TOGOSTACK et je certifie avoir le droit de la céder » |

### Proposition de spécification

| Rubrique | Ce qu'on y écrit |
|---|---|
| Identifiant proposé | `togostack-bb-[nom]`, `togostack-ext-[secteur]` ou `togostack-uc-[nom]` |
| Porteur | Administration ou opérateur proposant et rapporteur pressenti |
| Besoin | Problème résolu, usagers et administrations concernés |
| Recouvrement | Briques existantes et insuffisances |
| Équivalent GovStack | Spécification GovStack correspondante ou « Aucun » |
| Dépendances | Briques requises |
| Existant | Systèmes en production recensés dans `A8` |
| Premier usage | Projet ou pilote visé |
| Composition du groupe | Administrations, opérateurs et prestataires à associer |

### Commentaire

| Rubrique | Ce qu'on y écrit |
|---|---|
| Endroit visé | `togostack-[nom]-[version]#[référence]` ou numéro de section |
| Constat | Problème en une ou deux phrases |
| Proposition | Rédaction suggérée (facultative) |
| Auteur | Organisation ou « particulier » |

## Conventions de rédaction, style et licences (`CTB-09` à `CTB-15`)

- Identifiants en minuscules sans accent avec tirets, désignant une fonction et jamais un produit (`togostack-bb-identite`, jamais `togostack-bb-keycloak`).
- Aucun produit hors de la section 12 informative d'une brique ; aucun doublon avec `togostack-cfr` ; valeurs non fixées laissées nommément en blanc avec mention de l'instance compétente ; normes citées par référence publique (`RFC 9700`, `OpenAPI 3`, `ISO 8601`).
- Une phrase de conclusion en tête de section, style français direct, tableaux pour rôles/étapes/options, termes renvoyés au [Glossaire (A5)](terminology-glossary.md), sigle développé à sa première apparition (`GLO-04`), jamais « agent » seul (`agent public` ou `agent IA`, `GLO-05`).

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `CTB-09` | Doit | Une nouvelle exigence indique son niveau, son mode de vérification et son origine | Revue | Cadre § 1.2 |
| `CTB-10` | Doit | Une demande qui ajoute ou durcit une exigence « doit » propose le test ou la preuve qui la vérifie | Revue | Cadre § 1.2 |
| `CTB-11` | Doit | Une demande d'effet majeur est accompagnée d'une note de migration | Revue | Cadre § 1.3 |
| `CTB-12` | Devrait | Une demande qui touche des systèmes en production propose leur vague d'application | Revue | Cadre § 1.2 |
| `CTB-13` | Peut | Une demande est accompagnée d'une démonstration sur la GovTech Sandbox | Test | Nouveau |
| `CTB-14` | Doit | Le contributeur accepte la publication de sa contribution sous la licence de la TOGOSTACK et certifie avoir le droit de la céder | Revue | Nouveau |
| `CTB-15` | Doit | Tout extrait d'une source extérieure est cité avec sa source et sa licence | Revue | Nouveau |

## Liste de contrôle avant soumission d'une brique

Vérifier les 13 sections du gabarit [B4](../architecture/specification-framework.md) : identifiants/versions/dépendances (section 1), historique cassant/non cassant (2), termes propres uniquement (3), fonctions clés sans produit (4), exigences `FR` atomiques et testables (5), contrats OpenAPI ou normes (6), connecteur MCP / carte A2A / fonctions fermées aux agents (7), extensions `CFR` sans toucher aux intangibles (8), modèles de données liés au modèle commun (9), parcours et reprise (10), comportement sur les 4 profils et variante embarquée (11), implémentation de référence informative et matrice de maturité (12), tests reliés à chaque `Doit` (13).

> **Note d'archive :** l'ancien guide de contribution issu du clone GovStack (`contributing.md`, pointant vers Jira GovStack) est conservé hors publication dans `_reference/govstack/contributing.md`.
