# Profils de déploiement et architecture embarquée (B7, B12)

> **Livrables :** `B7` (Profils de déploiement) et `B12` (Architecture embarquée) · **Version source :** `Non renseignée` · **État A3 :** `Non renseigné` · **Disponibilité :** `Partielle` (règles générales attestées dans B1, B5 et Présentation ; spécifications détaillées B7 et B12 à venir)

## En bref

Une brique TOGOSTACK expose les mêmes interfaces dans les quatre profils de déploiement (`DEP-01`, `DEP-02`) ; seuls changent le lieu d'exécution, l'hébergement et l'exploitant. Une administration peut changer de profil sans refaire ses agents IA ni sa base de connaissance (`DEP-04`).

## Les quatre profils de déploiement

| Profil | Pour qui | Organisation et exécution (B1 § 5 & Présentation) | Exigence associée | Essai de réception proposé (B1 § 5) |
|---|---|---|---|---|
| **Hébergé** | Petites administrations, communes | Instances partagées nationales où données, droits et espaces de travail sont cloisonnés ; rien à exploiter sur place | `DEP-03` | Tenter de lire le dossier d'une autre commune avec un compte valide : aucune divulgation |
| **Standard** | Administrations dotées d'une équipe informatique | L'administration exploite sa propre pile locale raccordée aux briques nationales par interfaces explicites | `QUA-05` | Couper la liaison centrale : la consultation locale autorisée reste possible, les échanges distants passent en attente |
| **Confidentiel** | Systèmes traitant des données classifiées | Traitements et traces classifiés restent dans l'installation ; dérogation explicite examinée pour tout recours à un modèle | `DEP-06` | Vérifier qu'aucune donnée classifiée ne quitte le périmètre (y compris journaux et appels de modèle) |
| **Périphérie** | Sites isolés, connexion ou alimentation instables | Fonctions minimales locales, références locales datées, file d'opérations à transmettre et resynchronisation sans perte | `DEP-08` | Saisir hors connexion, couper la synchronisation puis reprendre : aucun conflit silencieux ni double effet |

## Architecture embarquée (`B12`) — À venir

![Spécification en préparation](assets/coming-soon.svg)

La spécification détaillée du sous-ensemble embarqué (**B12**) et des règles de dimensionnement de **B7** reste **À venir**.

> **Décision ouverte `DA-32` :** le comité d'architecture doit trancher si l'architecture embarquée (`B12`) précise le profil **Périphérie** ou constitue un cinquième profil distinct. Dans l'attente, chaque brique déclare en section 11 son comportement sur les quatre profils et précise sa variante embarquée ou l'absence de variante (`DEP-05`).

## Références externes d'infrastructure souveraine

Les considérations générales sur le cloud souverain et l'exemple *Sovereign Cloud Stack (SCS)* issus du clone GovStack ne créent pas d'exigence nationale et sont classés séparément dans [Références externes GovStack et Cloud souverain](govstack-references.md).

[Retour à la rubrique Architecture](README.md)
