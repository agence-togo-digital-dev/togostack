# Architecture d'interopérabilité

`togostack-interoperabilite` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

L'architecture d'interopérabilité fixe la façon dont les systèmes de l'État se parlent : entre administrations, avec les acteurs tiers, et désormais avec les agents IA. Elle distingue quatre types d'échange, chacun avec son canal, son protocole et ses garanties.

| Échange | Canal | Protocole | Effet principal |
|---|---|---|---|
| Entre deux administrations | Médiateur d'échange, par le réseau sécurisé inter-administration (RSIA) | API (interfaces de programmation) REST (Representational State Transfer) décrites en OpenAPI ; événements | Chaque échange est authentifié, autorisé par le fournisseur et prouvé |
| Entre un agent IA et une brique | Connecteur MCP de la brique | Model Context Protocol (MCP) | L'agent IA agit avec l'identité déléguée de la personne servie |
| Entre deux agents IA | Carte d'agent IA et appel de tâche | Agent2Agent (A2A) | Un agent IA ne confie à un autre que ce qu'il a lui-même le droit de faire |
| Avec un acteur tiers | Point d'accès des tiers, puis médiateur | Mêmes API, sur réseau dédié et TLS (Transport Layer Security) mutuel | Seule une organisation habilitée entre, et seulement dans son espace de données |

Une règle vaut pour les quatre : l'identité de la personne voyage avec l'appel. Le jeton de l'usager, ou le jeton délégué à un agent IA, accompagne chaque échange jusqu'à la brique qui détient la donnée, et c'est elle qui décide. Par exemple, quand l'Institut national d'assurance maladie (INAM) interroge l'état civil d'une commune pour vérifier la naissance d'un enfant ayant droit, la commune voit pour quel assuré la question est posée et applique ses propres droits.

## Objet et état

Ce document décrit les canaux, les protocoles et les règles d'échange de la TOGOSTACK, et le passage de l'identité de l'usager d'un bout à l'autre d'un échange.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-interoperabilite` |
| Livrable | B3 du catalogue, Architecture d'interopérabilité |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | Architecture de référence (B1, `togostack-architecture`) ; exigences transversales (B5, `togostack-cfr`) ; contrat natif IA (B6, `togostack-cfr-ia`) ; spécification de la brique Médiateur d'échange (`togostack-bb-mediateur` 0.1.0) ; spécification de la brique Identité et délégation (`togostack-bb-identite` 0.1.0) ; registre des décisions d'architecture (A7, `togostack-decisions` : DA-01, DA-02) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Le document s'applique à tout échange qui franchit la frontière d'une administration ou qui implique un agent IA. Les échanges internes à une administration suivent les conventions d'API de la section 2, sans être tenus de passer par le médiateur.

Les obligations propres à ce document portent le préfixe INT ; leur niveau s'écrit en capitales, dans la colonne Niveau et dans l'énoncé. Elles complètent les exigences ARC et SEC des exigences transversales (B5) et les exigences IA du contrat natif IA (B6), sans les répéter.

## Les niveaux d'interopérabilité

### Quatre niveaux

L'interopérabilité ne se réduit pas à la technique : deux systèmes peuvent être reliés et ne rien se comprendre. La TOGOSTACK traite les quatre niveaux retenus par les cadres d'interopérabilité publics.

| Niveau | Question | Réponse de la TOGOSTACK |
|---|---|---|
| Juridique | L'échange est-il permis ? | Base légale, convention de partage ou consentement, référencés dans l'autorisation du médiateur ; régimes d'accès des espaces de données (B13) |
| Organisationnel | Qui fournit, qui consomme, qui répond ? | Le fournisseur accorde l'accès et reste propriétaire de ses données ; le consommateur répond de leur usage |
| Sémantique | Les deux parties donnent-elles le même sens aux données ? | Identifiants nationaux, modèle commun de données et de connaissance (B10), registres de référence, normes sectorielles comme FHIR (Fast Healthcare Interoperability Resources) pour la santé |
| Technique | Les systèmes peuvent-ils se joindre ? | Médiateur d'échange, API OpenAPI, MCP, A2A, événements, point d'accès des tiers |

### Ce que le médiateur ne fait pas

Le médiateur transporte et prouve ; il ne traduit pas. Il ne transforme pas les contenus métier, ne fusionne pas de données et ne décide pas des droits métier. La cohérence sémantique est la responsabilité des fournisseurs, sur la base du modèle commun.

## Les conventions communes d'API

### Forme des interfaces

Toute interface de la TOGOSTACK suit les mêmes conventions, pour qu'un intégrateur qui en connaît une les connaisse toutes.

| Sujet | Convention |
|---|---|
| Description | OpenAPI 3 ou supérieur ; le contrat est publié au médiateur et au portail avant l'ouverture du service |
| Style | REST sur HTTPS ; ressources nommées au pluriel, en minuscules, avec des tirets |
| Formats | JSON (JavaScript Object Notation) encodé en UTF-8 ; dates et heures ISO 8601 en temps universel ; montants en francs CFA avec le code XOF |
| Identifiants | Identifiants stables et opaques ; identifiants nationaux quand ils existent : e-ID pour une personne, numéro d'immatriculation pour une entreprise |
| Versions | Version majeure dans le chemin (/v1/) ; la version majeure précédente reste servie au moins douze mois après la publication de la suivante |
| Lecture en masse | Pagination par curseur ; filtres et tri nommés dans le contrat |
| Écriture | Clé d'idempotence sur toute création ; aucune relance automatique d'une écriture sans cette clé |
| Erreurs | Forme commune fondée sur la RFC (Request for Comments) 9457 : type, titre, code d'état, détail, identifiant de corrélation ; l'erreur du médiateur se distingue de la réponse métier du fournisseur |
| Corrélation | Un identifiant de trace, au format Trace Context du W3C (World Wide Web Consortium), accompagne l'appel de bout en bout |
| Langue | Les libellés destinés à l'usager sont en français et séparés du code, pour être traduits dans les langues nationales |

### Les événements

Une brique signale un changement d'état par un événement plutôt que d'obliger les autres à l'interroger sans cesse.

| Aspect | Convention |
|---|---|
| Format | L'enveloppe suit CloudEvents : type, source, identifiant, date, sujet ; le contenu est décrit par un schéma publié. |
| Transport | Entre administrations, les événements passent par la fonction de publication et d'abonnement du médiateur d'échange. |
| Contenu minimal | Un événement annonce un fait et renvoie à la ressource ; il ne transporte pas de donnée personnelle au-delà de l'identifiant nécessaire. L'abonné relit la ressource avec ses propres droits. |
| Livraison | Chaque événement a un identifiant qui permet à l'abonné d'écarter les doublons ; les garanties de livraison et le traitement des échecs sont documentés. |

## Entre administrations : le médiateur d'échange

### Le principe

Tout échange entre deux administrations passe par le médiateur d'échange. Il est proposé que le RSIA en soit l'implémentation de référence (DA-22).

Le médiateur suit le modèle fédéré : un plan de contrôle national tient les membres, les applications, les services publiés, les autorisations et la chaîne de confiance ; chaque administration exploite, ou loue en profil Hébergé, un point d'échange par lequel passent ses appels. Les données vont directement du point d'échange du consommateur à celui du fournisseur.

### Le cycle d'un service

Un service devient accessible en six étapes, toutes tracées.

- L'administration est admise comme membre, et son point d'échange est rattaché à la chaîne de confiance.

- Elle inscrit l'application qui fournit ou consomme le service.

- Le fournisseur publie le service, avec son contrat OpenAPI et sa version.

- Le consommateur découvre le service dans l'annuaire et demande l'accès à des opérations précises.

- Le fournisseur accorde l'accès, en référençant la base légale, la convention ou le consentement qui le fonde.

- Chaque appel est vérifié, transporté, puis prouvé par une trace signée et horodatée dans les deux points d'échange.

### Adressage

Un service s'adresse par un nom logique qui désigne le membre, l'application et le service, jamais par une adresse réseau. Le format est celui du médiateur : /r1/{instance}/{classe}/{membre}/{application}/{service}/{chemin}. Les codes d'instance et de classe de membre sont fixés par la nomenclature nationale du médiateur.

### Échanges synchrones et différés

Une consultation attend sa réponse ; une démarche qui peut attendre utilise un événement ou un rappel documenté. Un consommateur qui ne reçoit pas de réponse après une écriture vérifie l'état auprès du fournisseur avant toute relance.

## Le passage de l'identité de l'usager

### Le problème

Quand l'administration A interroge l'administration B pour le compte d'un usager, B a besoin de savoir pour qui la question est posée. Sans cela, B n'applique que les droits de l'application de A, c'est-à-dire un compte technique partagé, ce que le principe P4 exclut.

### La solution retenue

L'identité de l'usager voyage sous la forme d'un jeton émis par la brique Identité et délégation, distinct de l'identité technique de l'application.

| Règle | Ce qu'elle impose |
|---|---|
| Deux identités par appel | Le médiateur authentifie l'application consommatrice par son certificat ; le jeton de l'usager, transmis avec l'appel, désigne la personne pour qui l'application agit. |
| Un jeton par destinataire | L'application de A n'envoie pas à B le jeton qu'elle a reçu de l'usager : elle l'échange auprès de la brique Identité contre un jeton dont le destinataire est le service de B (échange de jeton, RFC 8693 ; indicateur de ressource, RFC 8707). Un jeton volé chez B ne sert donc à rien ailleurs. |
| La chaîne visible | Quand un agent IA agit pour l'usager, le jeton nomme l'agent IA dans le champ act, emboîté pour chaque sous-agent IA ; B voit qui est servi et qui agit. |
| La décision chez le fournisseur | B vérifie la signature du jeton, son destinataire, sa durée et ses droits, puis applique ses propres règles métier. Le médiateur ne remplace pas cette vérification. |
| Pas d'en-tête de confiance | Un en-tête qui déclare une identité sans preuve signée n'est jamais accepté. |

### Les cas sans usager

Un traitement planifié, une synchronisation de registre ou un calcul statistique n'agissent pour aucune personne. Ils utilisent l'identité de l'application seule, avec des droits limités à leur fonction, et l'autorisation du fournisseur le précise. Un tel appel ne lit aucune donnée personnelle hors de la finalité déclarée pour ce traitement.

## Les agents IA : MCP et A2A

### MCP, entre un agent IA et une brique

Chaque brique publie un connecteur MCP unique qui expose, sous forme d'outils, les fonctions ouvertes aux agents IA.

| Règle | Ce qu'elle impose |
|---|---|
| Le connecteur appelle l'API | Il n'a aucun accès propre aux données : il traduit un appel d'outil en appel de l'API publiée, avec le jeton délégué de l'agent IA. |
| Le connecteur est une ressource protégée | Il publie ses métadonnées (RFC 9728) et désigne la brique Identité comme son serveur d'autorisation ; l'agent IA demande un jeton dont il est le destinataire. |
| Chaque outil est classé | Lecture, écriture ou action irréversible ; une action irréversible déclenche une validation humaine. |
| Les données restent des données | Un contenu saisi par un tiers est rendu à l'agent IA comme une donnée, distincte des descriptions d'outils et des consignes. |
| Entre administrations | Un agent IA de l'administration A qui a besoin d'un outil de B appelle le connecteur de B à travers le médiateur, comme une application ; il n'ouvre pas de canal parallèle. |

### A2A, entre deux agents IA

Un agent IA peut confier une tâche à un autre agent IA, par exemple un assistant du guichet qui sollicite l'agent IA d'instruction d'un ministère.

- L'agent IA appelé publie une carte A2A signée : son nom, son propriétaire, ses compétences, le point d'appel et le mode d'authentification attendu. La carte est inscrite au registre des agents IA.

- L'agent IA appelant transmet la tâche avec le jeton délégué de la personne servie, réduit au périmètre de la tâche ; l'agent IA appelé n'obtient jamais plus de droits que l'appelant.

- Entre administrations, l'appel A2A passe par le médiateur.

- Chaque tâche a un identifiant suivi de bout en bout dans les traces des deux agents IA.

### Les versions des protocoles

MCP et A2A évoluent vite. L'acte de publication désigne la version de chaque protocole que les briques mettent en œuvre ; il peut désigner un protocole successeur si l'un d'eux est remplacé (IA-13). Les connecteurs et les cartes indiquent la version qu'ils servent.

## Les acteurs tiers

### Le point d'accès des tiers

Une organisation extérieure à l'administration, comme une clinique, une banque, un opérateur de téléphonie ou un éditeur, accède aux services publics par un point d'accès dédié.

| Condition | Ce qu'elle impose |
|---|---|
| Habilitation préalable | L'organisation est admise par la brique Habilitation des tiers ; elle reçoit un certificat délivré par l'autorité désignée. |
| Réseau dédié | La liaison passe par un réseau privé virtuel ou par un réseau étendu défini par logiciel (SD-WAN), et l'authentification TLS est mutuelle (DA-02). |
| Périmètre limité | Le point d'accès ne la mène qu'aux services ouverts à l'espace de données sectoriel où elle est admise ; elle n'entre pas dans le domaine inter-administrations. |
| Mêmes règles | Ses utilisateurs et ses agents IA sont identifiés et leurs droits vérifiés à chaque appel, comme ceux d'une administration. |

### Les espaces de données sectoriels

Les règles propres à chaque secteur, comme les régimes d'accès et la certification des logiciels, relèvent de l'espace de données sectoriel (B13) et de l'extension sectorielle concernée. Pour la santé, le format d'échange est FHIR (DA-01) ; pour l'agriculture, il sera fixé par son extension.

## Règles d'interopérabilité

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| INT-01 | DOIT | Le contrat OpenAPI d'un service DOIT être publié au médiateur avant l'ouverture du service à un consommateur. | Test | Médiateur FR-07 |
| INT-02 | DOIT | Un service DOIT être adressé par son nom logique au médiateur, jamais par une adresse réseau. | Test | Nouveau |
| INT-03 | DOIT | L'autorisation d'accès à un service DOIT référencer la base légale, la convention ou le consentement qui la fonde. | Revue | Médiateur FR-11 |
| INT-04 | DOIT | Une erreur DOIT suivre la forme commune fondée sur la RFC 9457, avec un identifiant de corrélation. | Test | Cadre ARC-10 |
| INT-05 | DOIT | Un identifiant de trace au format Trace Context du W3C DOIT accompagner chaque appel de bout en bout. | Test | Nouveau |
| INT-06 | DOIT | Toute opération de création DOIT accepter une clé d'idempotence, condition de toute relance automatique. | Test | Cadre ARC-12 |
| INT-07 | DOIT | Un appel fait pour un usager DOIT transporter un jeton de l'usager ou un jeton délégué, distinct de l'identité de l'application. | Test | Cadre SEC-03 |
| INT-08 | DOIT | Le jeton transmis à un fournisseur DOIT avoir ce fournisseur pour destinataire. | Test | Nouveau |
| INT-09 | DOIT | Le fournisseur DOIT vérifier lui-même le jeton de l'usager et appliquer ses propres droits, même après le contrôle du médiateur. | Test | Cadre SEC-03 |
| INT-10 | DOIT | Un en-tête qui déclare une identité sans preuve signée DOIT être refusé. | Test | Médiateur FR-18 |
| INT-11 | DOIT | Un appel sans usager DOIT utiliser l'identité de l'application, avec des droits limités à la finalité déclarée. | Audit | Nouveau |
| INT-12 | DOIT | Un événement entre administrations DOIT suivre l'enveloppe CloudEvents, avec pour seule donnée personnelle l'identifiant nécessaire de la personne concernée. | Test | Nouveau |
| INT-13 | NE DOIT PAS | Un connecteur MCP NE DOIT PAS accéder aux données par un autre chemin que l'API publiée de sa brique. | Revue | Cadre IA-03 |
| INT-14 | DOIT | Un connecteur MCP DOIT refuser tout jeton dont il n'est pas le destinataire. | Test | Identité, section 7 |
| INT-15 | DOIT | Une tâche confiée par A2A DOIT transmettre un jeton délégué réduit au périmètre de la tâche. | Test | Cadre AGT-03 |
| INT-16 | DOIT | Un appel MCP ou A2A entre deux administrations DOIT passer par le médiateur d'échange. | Audit | Cadre ARC-03 |
| INT-17 | NE DOIT PAS | Un acteur tiers NE DOIT PAS accéder à d'autres services que ceux ouverts à l'espace de données où il est admis. | Test | DA-02 |
| INT-18 | DEVRAIT | Une démarche qui peut attendre DEVRAIT utiliser un événement ou un rappel plutôt qu'une interrogation répétée. | Revue | Nouveau |
