# Architecture de référence

`togostack-architecture` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

L'architecture de référence dit comment les briques de la TOGOSTACK s'assemblent pour former le système d'information de l'État : ce qui est construit une fois pour tous au niveau national, ce que chaque administration exploite chez elle, et par où passent les usagers, les agents IA et les acteurs tiers.

Mutualiser une capacité ne veut pas dire centraliser les données. Les capacités communes, comme l'identité, les échanges, la signature ou la passerelle de modèles, sont spécifiées et opérées une fois ; les données restent sous la responsabilité de l'administration qui les produit. Par exemple, un centre hospitalier universitaire (CHU) de Lomé et la Caisse nationale de sécurité sociale (CNSS) utilisent la même brique Identité et délégation, mais chacun garde ses dossiers dans ses propres systèmes.

| Couche | Ce qu'elle contient | Ce qu'elle apporte |
|---|---|---|
| Canaux | Portail service-public.gouv.tg, application mobile et messagerie, SMS et USSD (messages et codes courts sur téléphone simple), guichet assisté, agents IA | Chaque usager accède au service par le canal qui lui convient, y compris sans smartphone |
| Couche d'interfaces | API (interfaces de programmation) décrites en OpenAPI, connecteurs MCP (Model Context Protocol), cartes d'agents IA A2A (Agent2Agent), événements | Toute fonction est accessible de la même façon, par une application ou par un agent IA |
| Pile mutualisée nationale | Les briques communes, en quatre ensembles : confiance et identité, échanges et services, données et connaissance, intelligence artificielle | Aucune administration ne reconstruit ce qui existe déjà |
| Médiateur d'échange | Le réseau sécurisé inter-administration (RSIA) | Tout échange entre administrations est authentifié, autorisé et prouvé |
| Piles par administration | Point d'échange, applications métier, bureau de travail et gestion électronique des documents (GED), connaissance locale, agents IA métier, selon le profil de déploiement | Chaque administration garde la maîtrise de ses données et de son métier |

Trois règles structurent l'ensemble. Une administration réutilise une brique commune au lieu d'en construire une équivalente. Elle n'échange avec une autre administration que par le médiateur d'échange. Elle n'expose une fonction que par une interface publiée, la même pour une application et pour un agent IA.

## Objet et état

Ce document décrit l'architecture d'ensemble de la TOGOSTACK : ses couches, la répartition des briques entre le niveau national et les administrations, les parcours qui les traversent et le rattachement des plateformes en service.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-architecture` |
| Livrable | B1 du catalogue, Architecture de référence |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | Principes directeurs (B2, `togostack-principes`) ; cadre de spécification (B4, `togostack-cadre`) ; exigences transversales (B5, `togostack-cfr`) ; contrat natif IA (B6, `togostack-cfr-ia`) ; profils de déploiement (B7, `togostack-profils`) ; état des lieux de l'existant (A8, `togostack-existant`) ; registre des décisions d'architecture (A7, `togostack-decisions`) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Une fois publiée, l'architecture de référence s'impose à tout projet numérique de l'État soumis à la revue d'architecture. Elle ne décrit aucune brique en détail : chaque brique a son dossier de spécification (famille C), et l'interopérabilité fait l'objet du livrable Architecture d'interopérabilité (B3).

Les obligations propres à ce document portent le préfixe REF. Elles s'écrivent comme les exigences du cadre de spécification : un niveau en capitales (DOIT, NE DOIT PAS, DEVRAIT, PEUT), repris dans l'énoncé, un énoncé en une phrase, un mode de vérification (Test, Revue ou Audit) et une origine. Elles s'ajoutent aux exigences transversales (B5) sans les répéter.

## Vue d'ensemble

### Le schéma d'ensemble

![Architecture de référence de la TOGOSTACK](assets/b1-reference-architecture.png)

L'architecture se lit en couches superposées, traversées par des garanties communes : l'identité déléguée, la vérification des droits à chaque appel et des traces au format commun.

Le schéma se lit de haut en bas. Un usager, un agent public ou un agent IA entre par un canal ; le canal appelle une interface publiée ; l'interface est servie par une brique de la pile mutualisée ou par une application d'une administration ; quand la demande concerne une autre administration, elle passe par le médiateur d'échange.

### Trois niveaux d'exécution

Une même brique peut s'exécuter à trois niveaux ; le niveau change l'exploitant et le lieu, jamais l'interface.

| Niveau | Ce qui s'y exécute | Qui l'exploite |
|---|---|---|
| National | La pile mutualisée : briques communes, instances partagées du profil Hébergé, plan de contrôle du médiateur, passerelle nationale de modèles, catalogues et registres nationaux | Les opérateurs désignés pour chaque brique, sous la régulation de l'Agence Togo Digital (ATD) |
| Administration | Les applications métier, le point d'échange, le bureau de travail et la GED, la connaissance locale, les agents IA métier, et les briques qu'une administration exploite elle-même en profil Standard ou Confidentiel | L'administration, par sa direction des systèmes d'information ou un prestataire |
| Terrain | Le sous-ensemble embarqué de la TOGOSTACK, sur un équipement léger, dans un site isolé : centre de santé, poste agricole, mairie rurale | L'administration de rattachement, avec une maintenance à distance |

### Ce que l'architecture apporte

L'architecture répond à quatre difficultés constatées sur les projets numériques de l'État.

| Difficulté constatée | Réponse de l'architecture |
|---|---|
| Chaque projet refait l'identification, les échanges, le paiement, la signature | Ces fonctions forment la pile mutualisée ; un projet les appelle au lieu de les reconstruire |
| Les systèmes ne se parlent pas | Un médiateur d'échange obligatoire entre administrations, des registres de référence lus à la source |
| Les choix dépendent de chaque prestataire | Chaque brique est définie par ses interfaces ; le produit qui la réalise est remplaçable |
| Les agents IA arrivent sans règle commune | Une couche d'interfaces commune aux applications et aux agents IA, une passerelle de modèles et un registre des agents IA nationaux |

## Les couches

### Les canaux

Un canal est le point d'entrée d'une personne dans le service ; aucun canal ne porte de règle métier, il appelle les interfaces publiées.

| Canal | Usage | Règle d'architecture |
|---|---|---|
| Portail service-public.gouv.tg | Information et démarches en ligne des usagers, adossées au guichet national des démarches administratives digitalisées (GNDAD) | Appelle la brique Guichet et workflow ; aucune démarche n'y est codée en dur |
| Application mobile et messagerie instantanée | Démarches simples, suivi, notifications | Mêmes interfaces que le portail |
| SMS et USSD | Suivi d'une démarche, notifications, démarches simples pour les usagers sans smartphone | Passe par la brique Messagerie et notifications |
| Guichet assisté | Un agent public réalise la démarche pour l'usager présent, avec son accord tracé | L'action est faite sous l'identité de l'agent public ; l'usager est enregistré comme bénéficiaire |
| Agents IA | Assistants des usagers et des agents publics | Passent par les connecteurs MCP, avec l'identité déléguée de la personne servie |

Le détail des parcours de l'usager, dans chaque canal, relève des patrons de service et d'interface (B11).

### La couche d'interfaces

La couche d'interfaces est la seule porte d'entrée d'une brique ; elle offre quatre formes d'accès, toutes décrites dans le dossier de la brique.

| Forme d'accès | Ce qu'elle offre |
|---|---|
| API | Toute fonction est exposée par une API décrite en OpenAPI (ARC-01). C'est l'interface de référence : les trois autres en dérivent. |
| Connecteur MCP | Les fonctions ouvertes aux agents IA sont exposées par un connecteur MCP unique par brique, publié au catalogue (IA-01). Le connecteur appelle l'API ; il n'ajoute aucun droit. |
| Carte d'agent IA A2A | Une brique qui héberge un agent IA publie sa carte, signée, pour qu'un autre agent IA puisse lui confier une tâche (IA-10). |
| Événements | Une brique signale ses changements d'état par des événements au format commun, publiés par le médiateur d'échange (ARC-13). |

Une fonction offerte à un agent IA reste toujours accessible par l'interface ordinaire (IA-08) : la couche d'interfaces ne crée pas de service réservé à l'IA.

### La pile mutualisée nationale

La pile mutualisée réunit les briques communes, regroupées en quatre ensembles ; un cinquième, le travail des agents publics, relève surtout des piles par administration.

| Ensemble | Briques | Ce qu'il apporte |
|---|---|---|
| Confiance et identité | Identité et délégation ; Autorisations fines ; Signature électronique ; Habilitation des tiers ; Consentement ; Portefeuille et attestations vérifiables | Savoir qui agit, pour qui, avec quels droits et avec quel accord |
| Échanges et services | Médiateur d'échange ; Guichet et workflow ; Paiements ; Messagerie et notifications | Faire circuler demandes et données entre administrations, et avec l'usager |
| Données et connaissance | Catalogue et gouvernance des données ; Lac, produits de données et décisionnel ; Registres et référentiels ; Base de connaissance fédérée ; Information géographique ; Archivage électronique | Disposer de données fiables, situées, conservées et servies avec leur source |
| Intelligence artificielle | Passerelle de modèles et d'outils ; Registre des agents IA ; Concepteur d'agents IA et de serveurs MCP ; Observabilité et sûreté de l'IA | Concevoir, inscrire, faire fonctionner et surveiller les agents IA |
| Travail des agents publics | Bureau de travail et GED | Donner à l'agent public un espace de travail et de documents commun |

La liste des briques est celle du catalogue des livrables ; son périmètre est inscrit au registre des décisions (DA-19).

### Le médiateur d'échange

Le médiateur d'échange relie les administrations entre elles : chacune y raccorde un point d'échange, et tout échange entre deux administrations le traverse (ARC-03).

Il sépare un plan de contrôle, national, qui tient les membres, les services publiés, les autorisations et la confiance, et un plan de données, réparti, qui transporte les échanges d'un point d'échange à l'autre. Le contrôle est central, mais les contenus ne le sont pas : les données vont directement du fournisseur au consommateur. Il est proposé que le RSIA en soit l'implémentation de référence (DA-22).

Un échange interne à une administration n'est pas tenu de passer par le médiateur. Un acteur extérieur à l'administration passe par le point d'accès des tiers (ARC-04), qui le mène au médiateur après vérification de son habilitation.

### Les piles par administration

Chaque administration assemble sa pile à partir de la même liste de composants ; seul le profil de déploiement change ce qu'elle exploite elle-même.

| Composant | Hébergé | Standard | Confidentiel | Périphérie |
|---|---|---|---|---|
| Point d'échange vers le médiateur | Mutualisé | Local ou mutualisé | Local, isolé | Différé, par le site de rattachement |
| Applications métier et services de traitement | Instances partagées | Locales | Locales | Sous-ensemble embarqué |
| Bureau de travail et GED | Instance partagée | Locale | Locale | Sous-ensemble embarqué |
| Fournisseur d'identité | Annuaire national hébergé | Local, fédéré au niveau national | Local | Cache local, durée bornée |
| Connaissance locale | Espace cloisonné | Locale, fédérée | Locale, non remontée | Copie locale datée |
| Agents IA métier | Instances partagées | Locaux | Locaux, passerelle locale | Petits modèles locaux |
| Traces | Cloisonnées, remontées | Locales, remontées | Restent sur place | Locales, remontées au retour de la connexion |

Les profils sont définis dans le livrable Profils de déploiement (B7), et le sous-ensemble embarqué dans le livrable Architecture embarquée (B12).

## Les parcours types

### Un usager dépose une demande

Le parcours le plus fréquent traverse le canal, le guichet, l'identité et, le plus souvent, au moins un échange entre administrations.

- L'usager ouvre la démarche sur le portail ; le guichet le renvoie vers la brique Identité, qui l'authentifie par l'e-ID, l'identité numérique nationale.

- Le guichet lit les données de l'usager dans les registres de référence, par le médiateur d'échange, au lieu de lui demander ses pièces.

- L'usager complète, signe si la démarche l'exige, et paie par la brique Paiements.

- Le dossier est instruit dans l'espace d'instruction du GNDAD par l'administration compétente ; l'usager est notifié par la brique Messagerie.

- La décision est délivrée dans son portefeuille sous forme d'attestation vérifiable, et le dossier est versé à l'archivage à l'échéance.

### Une administration interroge une autre administration

Le consommateur demande un accès, le fournisseur l'accorde, et chaque appel est autorisé, transporté et prouvé par le médiateur.

- L'administration B publie son service au médiateur, avec son contrat OpenAPI.

- L'administration A demande l'accès ; B l'accorde après les formalités de partage requises.

- A appelle le service ; le médiateur vérifie l'autorisation de l'application et transmet le contexte d'identité de l'usager.

- B vérifie elle-même les droits de l'usager (SEC-03), répond, et chaque point d'échange conserve la preuve de l'échange.

### Un agent IA agit pour une personne

L'agent IA ne reçoit jamais plus de droits que la personne qu'il sert, et chaque appel reste vérifié par la brique appelée.

- L'agent IA est inscrit au registre des agents IA, avec son propriétaire, son périmètre et ses outils (AGT-01).

- La personne lance l'agent IA ; la brique Identité lui délivre un jeton délégué, limité à ses droits et à la durée de la tâche.

- L'agent IA appelle le modèle par la passerelle nationale (AGT-02) et les briques par leurs connecteurs MCP.

- Chaque brique applique ses propres droits, trace l'appel au format commun et renvoie des données portant leur source.

- Toute action irréversible déclenche une validation humaine dans le moteur de workflow (IA-04).

### Un acteur tiers raccorde son logiciel

Une clinique, une banque ou un éditeur n'entre jamais directement dans le domaine des administrations.

- L'organisation est habilitée par la brique Habilitation des tiers et reçoit un certificat de l'autorité désignée.

- Son logiciel se raccorde au point d'accès des tiers, sur un réseau dédié, avec une authentification TLS (Transport Layer Security) mutuelle (ARC-11).

- Le point d'accès la mène, par le médiateur, aux seuls services ouverts à son espace de données sectoriel (B13).

## Responsabilités

### Qui fait quoi

L'ATD fixe et contrôle l'architecture ; la réalisation et l'exploitation reviennent aux opérateurs et aux administrations.

| Acteur | Responsabilité dans l'architecture |
|---|---|
| ATD, Gouvernance digitale | Tient l'architecture de référence, conduit les revues d'architecture, rend l'avis conforme, tient le registre des décisions |
| Opérateur d'une brique commune | Exploite la brique au niveau national dans la classe de service déclarée, publie ses interfaces et ses versions |
| Administration | Choisit son profil, assemble sa pile, raccorde son point d'échange, reste propriétaire de ses données et responsable de leur usage |
| Agence nationale de la cybersécurité (ANCy) | Fixe les paramètres de sécurité et conduit les audits de sécurité |
| Instance de protection des données à caractère personnel (IPDCP) | Contrôle les traitements de données personnelles |
| Acteur tiers | Respecte les conditions de son habilitation et de l'espace de données où il est admis |

### La revue d'architecture

Tout nouveau projet numérique de l'État passe une revue d'architecture, qui vérifie qu'il s'inscrit dans l'architecture de référence avant que son marché soit lancé.

La revue répond à cinq questions : quelles briques communes le projet réutilise ; quelles fonctions il construit et pourquoi aucune brique ne les offre ; par où il échange avec les autres administrations ; dans quel profil il se déploie ; quelles fonctions il ouvre aux agents IA. Le dossier d'architecture qui y répond est joint au dossier d'avis conforme.

## Rattachement de l'existant

### Les plateformes en service

Les plateformes déjà en service sont rattachées à une brique ; elles en deviennent l'implémentation de référence quand elles en respectent les exigences, et suivent une trajectoire de mise en conformité quand elles s'en écartent.

| Plateforme | Brique de rattachement | Place dans l'architecture |
|---|---|---|
| e-ID | Identité et délégation, pour l'authentification des citoyens | Source de l'identité fondamentale des personnes ; la brique Identité s'y appuie sans la dupliquer |
| RSIA | Médiateur d'échange | Implémentation de référence proposée du médiateur, entre les piles des administrations (DA-22) |
| GNDAD et service-public.gouv.tg | Guichet et workflow | Guichet en ligne des usagers et back-office d'instruction des administrations |
| GouvCheck | Portefeuille et attestations vérifiables | Vérification des documents délivrés par l'administration |
| Fournisseur d'identité et annuaires des agents publics en service | Identité et délégation | Fournisseur d'identité et annuaires sources des agents publics |
| GED et progiciel de gestion en service | Bureau de travail et GED ; Backend métier | Composants des piles par administration |

L'inventaire complet, les produits en service et l'écart de chaque plateforme aux exigences figurent dans l'état des lieux de l'existant (A8).

### Le programme de digitalisation accélérée

Le programme de digitalisation accélérée de l'administration publique (PDAAP) dématérialise les démarches des administrations : chaque démarche qu'il produit s'appuie sur la brique Guichet et workflow et sur les briques communes, au lieu de développer ses propres fonctions d'identification, de paiement ou de notification.

## Règles de l'architecture

Les règles ci-dessous s'appliquent à tout projet numérique de l'État et à toute brique ; elles complètent les exigences transversales.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| REF-01 | DOIT | Un projet DOIT réutiliser la brique commune qui offre la fonction dont il a besoin, plutôt que d'en construire une équivalente. | Revue | Nouveau |
| REF-02 | DOIT | Un projet qui construit une fonction offerte par aucune brique DOIT le justifier dans son dossier d'architecture. | Revue | Nouveau |
| REF-03 | DOIT | Le dossier d'architecture d'un projet DOIT indiquer les briques réutilisées, les échanges avec d'autres administrations, le profil de déploiement et les fonctions ouvertes aux agents IA. | Revue | Nouveau |
| REF-04 | NE DOIT PAS | Un canal NE DOIT PAS implémenter de règle métier ; il appelle les interfaces publiées des briques et des applications. | Revue | Nouveau |
| REF-05 | DOIT | Une administration DOIT raccorder un point d'échange au médiateur d'échange avant tout échange avec une autre administration. | Audit | Cadre ARC-03 |
| REF-06 | DOIT | Une brique commune opérée au niveau national DOIT cloisonner les données de chaque administration qui l'utilise. | Test | Cadre DEP-03 |
| REF-07 | NE DOIT PAS | Une plateforme en service NE DOIT PAS être désignée implémentation de référence d'une brique avant la mesure de sa couverture des exigences. | Revue | A8 |
| REF-08 | DEVRAIT | Une administration dont l'équipe informatique n'a pas les moyens d'exploiter une pile DEVRAIT choisir le profil Hébergé. | Revue | Nouveau |
| REF-09 | DOIT | Tout nouveau projet numérique de l'ATD DOIT passer une revue d'architecture avant le lancement de son marché. | Revue | Nouveau |
| REF-10 | DOIT | Le dossier d'architecture DOIT être tenu à jour à chaque version majeure du système, dans le registre national des systèmes d'information. | Audit | Nouveau |
