# Résilience, exploitation et support

`togostack-resilience` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Un service public numérique reste disponible, se rétablit vite après une panne et est soutenu quand l'usager ou l'agent public rencontre une difficulté. Ce document fixe les moyens que la TOGOSTACK met en place pour y parvenir : classes de service, objectifs de reprise, sauvegardes testées, supervision commune et support organisé.

| Classe | Exemples | Disponibilité visée (proposée) | Perte de données admise, RPO (Recovery Point Objective), proposée | Délai de reprise, RTO (Recovery Time Objective), proposé |
|---|---|---|---|---|
| Critique | Identité, médiateur d'échange, guichet, paiements | 99,9 % par mois | 15 minutes au plus | 4 heures au plus |
| Importante | Signature, messagerie, bureau et gestion électronique des documents (GED), passerelle de modèles | 99,5 % par mois | 1 heure au plus | 24 heures au plus |
| Standard | Décisionnel, concepteur d'agents IA, outils internes | 99 % par mois | 24 heures au plus | 72 heures au plus |

Ces valeurs sont des objectifs par défaut proposés ; elles restent à fixer par l'acte de publication. Une brique peut les durcir dans sa spécification, jamais les assouplir.

Deux règles sont propres à la TOGOSTACK. Une panne du niveau national ralentit une administration sans l'arrêter (QUA-05). Une panne de l'IA n'interrompt aucune démarche, qui reste réalisable sans agent IA (QUA-04). Par exemple, si la passerelle de modèles est indisponible, un usager de Kpalimé dépose quand même sa demande d'extrait de casier judiciaire sur le portail ou au guichet.

## Objet et état

Ce document fixe les classes de service, les objectifs de reprise, les règles de sauvegarde, de continuité, de supervision, de maintenance et de support applicables aux briques de la TOGOSTACK et aux systèmes qui s'y raccordent.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-resilience` |
| Livrable | B9 du catalogue, Résilience, exploitation et support |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | Exigences transversales (B5, `togostack-cfr`), exigences QUA et SEC-10 ; profils de déploiement (B7, `togostack-profils`) ; sécurité et sûreté de l'IA (B8, `togostack-surete-ia`) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Les obligations propres à ce document portent le préfixe RES ; leur niveau s'écrit en capitales, dans la colonne Niveau et dans l'énoncé. Elles précisent les exigences QUA-01 à QUA-06 et QUA-10 des exigences transversales (B5).

## Les classes de service

### Choisir sa classe

Chaque brique et chaque système raccordé déclare sa classe de service (QUA-01). La classe se déduit de l'effet d'une interruption.

| Classe | Critère |
|---|---|
| Critique | Son interruption bloque des démarches sur l'ensemble du territoire ou d'autres briques qui en dépendent, ou empêche l'exercice d'un droit dans un délai légal |
| Importante | Son interruption ralentit le travail d'une ou plusieurs administrations sans bloquer les démarches des usagers, ou bloque une fonction pour laquelle un mode dégradé existe |
| Standard | Son interruption de quelques jours n'empêche aucune démarche |

Une brique dont dépend une brique de classe Critique est au moins de classe Critique pour les fonctions concernées, sauf si la brique dépendante a un mode dégradé documenté.

### Ce que chaque classe impose

| Obligation | Critique | Importante | Standard |
|---|---|---|---|
| Redondance | Oui, sur deux sites, bascule testée (QUA-02) | Oui, sur un site | Non exigée |
| Sauvegarde hors site | Continue ou au moins horaire | Quotidienne | Quotidienne |
| Test de restauration | Trimestriel | Semestriel | Annuel |
| Test de bascule | Semestriel | Annuel | Non exigé |
| Plan de continuité d'activité (PCA) et plan de reprise d'activité (PRA) | Écrit et testé | Écrit et testé | Écrit |
| Supervision | Permanente, astreinte | Heures ouvrées étendues | Heures ouvrées |
| Délai d'application d'un correctif de sécurité critique | 72 heures | 7 jours | 30 jours |

Les délais de correctif et les intervalles de test du tableau sont des valeurs par défaut proposées ; ils restent à fixer par l'acte de publication (DA-26, DA-27).

## Continuité et reprise

### Les modes dégradés

Chaque brique de classe Critique ou Importante décrit dans sa spécification ses modes dégradés : ce qui continue de fonctionner quand une dépendance est indisponible.

| Dépendance indisponible | Mode dégradé attendu |
|---|---|
| Niveau national injoignable | Les briques locales continuent ; les échanges vers le niveau national sont mis en file et repris sans perte (QUA-05) |
| Médiateur d'échange | Les consultations entre administrations sont suspendues avec un message clair ; les écritures sont mises en attente, jamais présentées comme faites |
| Identité | Les sessions ouvertes restent valides jusqu'à leur échéance ; aucune nouvelle délégation à un agent IA n'est accordée |
| Passerelle de modèles | Les agents IA sont indisponibles ; toutes les démarches restent réalisables par l'interface ordinaire et au guichet (QUA-04) |
| Paiements | La démarche est enregistrée ; le paiement est différé ou réalisé au guichet |
| Messagerie et notifications | Les notifications sont mises en file ; l'usager peut suivre sa démarche sur le portail |

### Le plan de continuité et de reprise

Chaque système de classe Critique ou Importante a un plan de continuité d'activité (PCA) et un plan de reprise d'activité (PRA) écrits, tenus à jour à chaque version majeure, et testés selon sa classe. Le plan dit qui décide de la bascule, dans quel ordre les services sont rétablis, comment les usagers et les administrations sont informés, et comment les données sont réconciliées après la reprise.

### L'ordre de reprise

Après une panne générale, les briques sont rétablies dans un ordre fixé : d'abord l'identité et le médiateur, dont tout dépend ; puis le guichet, les paiements et la messagerie ; puis les briques de données et de travail ; enfin les briques d'IA.

## Sauvegarde et restauration

### Ce qui est sauvegardé

Les bases de données, les documents, les configurations, les clés de chiffrement (séparément des données qu'elles protègent), les index de la base de connaissance et les journaux sont sauvegardés hors site (QUA-03). Une sauvegarde est chiffrée et conservée au Togo.

### Le test de restauration

Une sauvegarde n'est réputée valable que si sa restauration a été testée. Le test restaure les données dans un environnement distinct, vérifie leur intégrité et mesure le temps de reprise, comparé à l'objectif de la classe. Le résultat est enregistré et transmis au régulateur sur demande.

## Supervision et observabilité

### La supervision commune

Chaque brique publie son état de santé, ses mesures et ses traces au format commun (QUA-06). Les données sont collectées par la supervision de l'exploitant et, pour les indicateurs de service, consolidées au niveau national dans un tableau de bord de santé des plateformes.

| Signal | Contenu minimal |
|---|---|
| État de santé | Disponible, dégradé ou indisponible, avec l'état de chaque dépendance |
| Mesures | Temps de réponse, volume d'appels, taux d'erreur, saturation des ressources |
| Traces | Chaque appel, corrélé de bout en bout par son identifiant de trace |
| Journaux | Événements de sécurité et d'administration, au format commun et scellés (SEC-08, SEC-13) |

### L'observabilité de l'IA

La supervision des agents IA ajoute aux signaux ordinaires la qualité, les coûts et les incidents de sûreté, suivis par la brique Observabilité et sûreté de l'IA selon les règles de sécurité et sûreté de l'IA (B8). Une hausse anormale du coût ou du taux d'erreur d'un agent IA déclenche une alerte comme une panne.

### Les alertes

Une alerte est déclenchée quand un objectif de la classe de service est menacé. Elle désigne un responsable, est tracée jusqu'à sa clôture, et toute indisponibilité d'une brique de classe Critique donne lieu à un rapport écrit.

## Maintenance et versions

### Le rythme des versions

Les plateformes évoluent par versions planifiées : au plus une version majeure par période fixée par l'acte de publication (valeur proposée : un trimestre), des versions correctives à tout moment, et les correctifs de sécurité indépendamment du calendrier. Chaque version est annoncée, accompagnée de ses notes de version, et installée par la distribution automatisée (DEP-07).

### La version à support long

La distribution de référence propose une version à support long, maintenue pendant une durée fixée par l'acte de publication (valeur proposée : vingt-quatre mois), pour les administrations qui ne suivent pas chaque version. Elle reçoit les correctifs de sécurité pendant toute sa durée de support (QUA-10).

### Les fenêtres de maintenance

Une intervention planifiée sur une brique de classe Critique a lieu dans une fenêtre annoncée à l'avance, dans un délai fixé par l'acte de publication (valeur proposée : cinq jours ouvrés), hors des heures de forte affluence. Elle n'est pas comptée comme indisponibilité si elle respecte cette fenêtre.

## Le support

### Trois niveaux

Le support répond aux usagers, aux agents publics et aux administrations ; il est organisé en trois niveaux, reliés par un outil commun de suivi des demandes.

| Niveau | Qui | Ce qu'il traite |
|---|---|---|
| Niveau 1 | Centre de contact, assistant IA de support, guichets | Questions d'usage, orientation, incidents simples ; l'assistant IA s'appuie sur une base de connaissance de support et renvoie vers un humain |
| Niveau 2 | Équipe support de l'administration ou de l'opérateur | Incidents applicatifs, paramétrage, accès |
| Niveau 3 | Équipe produit ou éditeur de la brique | Anomalies du logiciel, correctifs |

### Les engagements de service

Chaque exploitant publie ses engagements de service : heures de support, délai de prise en charge et délai de résolution par gravité. Le délai court jusqu'à la résolution, pas seulement jusqu'à la prise en charge. Les délais du tableau sont des valeurs proposées, à fixer par l'acte de publication.

| Gravité | Définition | Prise en charge (proposée) | Résolution ou contournement (proposée) |
|---|---|---|---|
| Bloquante | Service indisponible pour tous, ou faille de sécurité exploitée | 30 minutes | 4 heures |
| Majeure | Fonction importante indisponible, sans contournement | 2 heures | 1 jour ouvré |
| Mineure | Gêne avec contournement | 1 jour ouvré | 10 jours ouvrés |

### Le suivi

Les engagements de service sont suivis par un rapport mensuel par plateforme : disponibilité réelle, incidents, délais tenus. Les rapports sont transmis à l'Agence Togo Digital (ATD), qui en publie la synthèse.

## Règles de résilience

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| RES-01 | DOIT | Une brique DOIT déclarer sa classe de service selon les critères de la section 1.1, avec les objectifs de disponibilité, de perte de données et de reprise qui s'y rattachent. | Revue | QUA-01 |
| RES-02 | DOIT | Une brique dont dépend une brique de classe Critique DOIT être au moins de classe Critique, sauf mode dégradé documenté de la brique dépendante. | Revue | Nouveau |
| RES-03 | DOIT | Une brique de classe Critique ou Importante DOIT décrire ses modes dégradés pour chaque dépendance indisponible. | Revue | QUA-05 |
| RES-04 | DOIT | Une écriture qui n'a pas pu être exécutée DOIT être mise en attente, sans être présentée à l'usager comme faite. | Test | Nouveau |
| RES-05 | DOIT | Un système de classe Critique ou Importante DOIT disposer d'un PCA et d'un PRA écrits, tenus à jour et testés selon sa classe. | Audit | Nouveau |
| RES-06 | DOIT | Une sauvegarde DOIT être chiffrée et conservée hors site au Togo, les clés étant sauvegardées séparément des données. | Audit | QUA-03 |
| RES-07 | DOIT | La restauration DOIT être testée à l'intervalle de la classe, avec mesure et enregistrement du temps de reprise. | Audit | QUA-03 |
| RES-08 | DOIT | Chaque brique DOIT publier son état de santé, celui de ses dépendances, ses mesures et ses traces au format commun. | Test | QUA-06 |
| RES-09 | DOIT | Toute indisponibilité d'une brique de classe Critique DOIT donner lieu à un rapport écrit. | Revue | Nouveau |
| RES-10 | DOIT | Une intervention planifiée sur une brique de classe Critique DOIT être annoncée à l'avance, dans le délai fixé par l'acte de publication. | Revue | Nouveau |
| RES-11 | DOIT | La distribution de référence DOIT proposer une version à support long, maintenue pendant la durée fixée par l'acte de publication. | Revue | QUA-10 |
| RES-12 | DOIT | Chaque exploitant DOIT rendre compte chaque mois du respect de ses engagements de service publiés. | Revue | Nouveau |
| RES-13 | DOIT | Un assistant IA de support DOIT renvoyer l'usager vers un humain quand il ne sait pas répondre ou quand l'usager le demande. | Test | AGT-09 |
| RES-14 | DEVRAIT | Une hausse anormale du coût ou du taux d'erreur d'un agent IA DEVRAIT déclencher une alerte, comme une panne. | Test | B8 |
