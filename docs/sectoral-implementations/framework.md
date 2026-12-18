# Espaces de données sectoriels

`togostack-espaces-donnees` · Version `0.2.0` · État : `Projet` · Mise à jour : `18/12/2026`

## En bref

Dans la santé ou l'agriculture, l'État n'est pas seul : cliniques, laboratoires, pharmacies, coopératives, banques, assureurs et éditeurs produisent et utilisent des données du secteur. Un espace de données sectoriel est le cadre commun qui leur permet d'échanger ces données avec l'administration, et entre eux, selon des règles fixées par l'État. Par exemple, une clinique privée de Lomé consulte, avec l'accord du patient, le compte rendu d'une hospitalisation au centre hospitalier universitaire (CHU) Sylvanus Olympio.

| Élément | Ce que fixe le modèle commun |
|---|---|
| Les rôles | Qui gouverne l'espace, qui l'opère, qui y fournit et qui y utilise des données |
| Le contenu | Ce que tout espace contient : registres du secteur, format d'échange, catalogue, point d'accès, règles d'accès, journal |
| Les régimes d'accès | Quatre régimes, du libre accès au traitement en environnement sécurisé, selon la nature des données et la finalité |
| La certification | Comment une organisation tierce et ses logiciels sont admis dans l'espace |
| Les agents IA externes | À quelles conditions l'agent IA d'un acteur tiers peut agir dans l'espace |

Le modèle est commun à tous les secteurs ; chaque extension sectorielle l'applique. Il est proposé que la santé soit la première extension (DA-21), avec FHIR (Fast Healthcare Interoperability Resources) comme format d'échange (DA-01) ; l'agriculture est la deuxième (DA-38).

## Objet et état

Ce document définit le modèle commun des espaces de données sectoriels de la TOGOSTACK : leurs rôles, leur contenu, leurs régimes d'accès, l'admission des acteurs tiers et les règles applicables à leurs agents IA.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-espaces-donnees` |
| Livrable | B13 du catalogue, Espaces de données sectoriels |
| Version | 0.2.0 |
| État | Projet |
| S'appuie sur | Architecture d'interopérabilité (B3, `togostack-interoperabilite`) ; modèle commun de données et de connaissance (B10, `togostack-modele-donnees`) ; exigences transversales (B5, `togostack-cfr`) et contrat natif IA (B6, `togostack-cfr-ia`), AGT-10 ; briques Habilitation des tiers, Consentement, Médiateur d'échange, Registres et référentiels ; décisions DA-01, DA-02, DA-21, DA-38 ; loi n° 2019-014 du 29 octobre 2019 relative à la protection des données à caractère personnel |
| Mise à jour | 18 décembre 2026 ; non validé |

L'espace de données est le dispositif d'échange d'un secteur ; l'extension sectorielle (`togostack-ext-[secteur]`) est la spécification qui le décrit. Ce document fixe ce que toutes les extensions ont en commun ; le gabarit d'extension sectorielle (J1) fixe leur plan.

Les obligations propres à ce document portent le préfixe ESP ; leur niveau s'écrit en capitales, dans la colonne Niveau et dans l'énoncé.

## Les rôles

### Cinq rôles

Chaque espace de données distingue cinq rôles ; une même organisation peut en tenir plusieurs.

| Rôle | Ce qu'il fait | Exemple en santé |
|---|---|---|
| Autorité de l'espace | Fixe les règles de l'espace : données couvertes, format, régimes d'accès, conditions d'admission. Agit par délégation du régulateur et dans le respect des exigences de la TOGOSTACK | Le ministère chargé de la Santé |
| Opérateur de l'espace | Exploite les composants communs : point d'accès, registres du secteur, catalogue, dépôt central s'il existe | Un opérateur désigné par le ministère |
| Fournisseur de données | Produit des données et les rend disponibles selon les règles de l'espace ; reste l'auteur de ce qu'il fournit | Une formation sanitaire, un laboratoire |
| Utilisateur de données | Accède aux données pour une finalité admise, dans le régime qui s'y applique | Un médecin traitant, un programme de santé publique, un chercheur |
| Personne concernée | La personne à qui se rapportent les données ; elle est informée et, quand la loi le prévoit, donne ou retire son accord | Le patient |

### Le rôle de l'Agence Togo Digital (ATD) et des autorités transversales

L'Agence Togo Digital (ATD), régulatrice de la TOGOSTACK, vérifie qu'une extension sectorielle respecte le modèle commun et les exigences transversales avant sa publication. L'Instance de protection des données à caractère personnel (IPDCP) contrôle les traitements de données personnelles de l'espace, et l'Agence nationale de la cybersécurité (ANCy) la sécurité de ses composants. L'autorité de l'espace ne peut assouplir aucune exigence intangible de la TOGOSTACK.

## Ce que contient un espace

### Les composants communs

Tout espace de données comprend les composants ci-dessous ; la plupart reposent sur une brique de la pile mutualisée.

| Composant | Rôle | Brique mobilisée |
|---|---|---|
| Registres du secteur | Qui est qui : personnes concernées, professionnels, établissements, produits | Registres et référentiels ; Identité |
| Format d'échange | Une norme d'échange imposée à tous, avec ses profils nationaux | Spécifique au secteur |
| Nomenclatures | Les codes communs du secteur | Registres et référentiels |
| Catalogue de l'espace | Les données disponibles, leurs fournisseurs, leur régime d'accès | Catalogue et gouvernance des données |
| Point d'accès des tiers | L'entrée des organisations tierces, sur réseau dédié et TLS (Transport Layer Security) mutuel | Médiateur d'échange ; Habilitation des tiers |
| Accords et consentements | Le recueil, la vérification et le retrait de l'accord des personnes | Consentement |
| Journal des accès | Qui a lu quoi, pour quelle finalité, avec quel droit ; consultable par la personne concernée | Journalisation commune ; Archivage |
| Dépôt central | Une copie de référence partagée, quand l'espace en a besoin | Spécifique au secteur |
| Catalogue des logiciels certifiés | Les logiciels admis à se raccorder à l'espace | Famille F |

### Les deux usages

Un espace sépare l'usage direct, au service d'une personne, de l'usage secondaire, pour la statistique, le pilotage ou la recherche. Les droits, les traces et les données diffèrent : l'usage secondaire porte sur des données pseudonymisées ou agrégées, sauf disposition légale contraire.

## Les régimes d'accès

### Quatre régimes

Chaque type de donnée de l'espace relève d'un régime d'accès, déclaré au catalogue de l'espace.

| Régime | Conditions d'accès | Exemples |
|---|---|---|
| Ouvert | Aucune condition ; données publiées sous licence ouverte | Liste des établissements de santé, prix indicatifs des intrants |
| Sur habilitation | Organisation admise dans l'espace, pour une finalité inscrite dans son habilitation | Disponibilité des médicaments, stocks d'engrais |
| Avec l'accord de la personne | Organisation admise, finalité admise, et accord de la personne concernée vérifié à chaque accès, sauf exception prévue par la loi | Dossier d'un patient pour un médecin d'une autre formation sanitaire |
| Environnement sécurisé | Les données ne quittent pas l'environnement de l'opérateur ; l'utilisateur y conduit ses traitements et n'en sort que des résultats agrégés contrôlés | Recherche sur des données de santé ; évaluation d'une politique agricole |

### Les règles communes à tous les régimes

- L'accès est accordé pour une finalité déclarée ; une donnée obtenue pour une finalité n'est pas réutilisée pour une autre.

- Chaque accès est journalisé et la personne concernée peut consulter le journal des accès à ses données.

- Un accès d'urgence, par exemple pour soigner un patient inconscient, est permis sans accord préalable si l'extension le prévoit ; il est journalisé comme tel et contrôlé a posteriori.

- Pouvoir techniquement appeler un service ne vaut jamais droit d'accès : le régime s'applique à chaque appel.

## L'admission des acteurs tiers

### L'habilitation de l'organisation

Une organisation tierce entre dans un espace en quatre étapes, conduites par la brique Habilitation des tiers.

| Étape | Ce qui se passe |
|---|---|
| Demande | L'organisation dépose son dossier : identité légale, activité, finalités visées, responsable de la protection des données, logiciels utilisés. |
| Examen | L'autorité de l'espace vérifie les conditions du secteur, par exemple l'autorisation d'exercer d'une clinique. |
| Habilitation | L'organisation est inscrite avec ses finalités et ses régimes d'accès ; elle reçoit un certificat de l'autorité désignée et accède par le point d'accès des tiers (DA-02). |
| Suivi | L'habilitation a une durée ; elle est suspendue ou retirée en cas de manquement, avec effet immédiat sur tous ses accès. |

### La certification des logiciels

Un logiciel qui se raccorde à l'espace, comme un logiciel de dossier patient ou de gestion de coopérative, est certifié : il passe la suite de tests de conformité du format d'échange et des exigences de sécurité de l'espace. Les logiciels certifiés sont inscrits au catalogue des logiciels conformes ; une nouvelle version majeure repasse les tests.

### Les utilisateurs de l'organisation

Les utilisateurs d'une organisation habilitée sont identifiés individuellement, jamais par un compte partagé ; l'organisation tient leur liste à jour et retire sans délai l'accès d'une personne qui la quitte.

## Les agents IA externes

L'agent IA d'un acteur tiers, par exemple l'assistant d'une clinique ou le conseiller numérique d'une coopérative, peut agir dans l'espace aux mêmes conditions qu'un agent IA de l'administration, et à quelques conditions de plus.

| Condition | Ce qu'elle impose |
|---|---|
| Habilité avec son organisation | Il est inscrit au registre des agents IA, rattaché à l'organisation habilitée, et son périmètre est limité à l'espace où elle est admise (AGT-10). |
| Délégation par une personne | Il agit avec un jeton délégué par un utilisateur de l'organisation ou par la personne concernée ; il n'a jamais plus de droits qu'elle. |
| Même régime | Il est soumis au régime d'accès de chaque donnée ; l'accord d'une personne donné à l'organisation ne vaut pour son agent IA que si l'accord le prévoit. |
| Sans réutilisation | Les données obtenues dans l'espace ne servent pas à entraîner un modèle, sauf dans l'environnement sécurisé et pour une finalité admise. |
| Homologué | Il réussit la campagne d'essais correspondant à son niveau de risque (sécurité et sûreté de l'IA, B8) ; dans la santé, il est de risque élevé dès qu'il lit un dossier patient. |
| Suspendu au besoin | L'autorité de l'espace et le régulateur peuvent le suspendre sur-le-champ. |

## Les extensions sectorielles

### La santé

Il est proposé que la santé soit la première extension sectorielle (DA-21). Son espace réunit l'index des patients relié à l'e-ID, les annuaires des professionnels et des établissements, les terminologies communes, un dépôt central du dossier commençant par une synthèse minimale, et le journal des accès. Le format d'échange est FHIR (DA-01), avec des profils nationaux fixés avec le ministère chargé de la Santé. La formation sanitaire reste l'auteur de ce qu'elle verse ; le dépôt central en tient la copie de référence partagée, ce qui constitue un écart limité au principe P2.

### L'agriculture

L'agriculture est la deuxième extension sectorielle (DA-38). Son espace réunit le registre des exploitants et des exploitations, les parcelles et leurs données géographiques, les coopératives et les fournisseurs d'intrants, les nomenclatures des cultures et des produits, et les données de marché. Il sert les programmes d'appui aux exploitants, la distribution des intrants, le conseil agricole et l'accès des exploitants au financement, avec un accès sur habilitation pour les banques, les assureurs et les acheteurs. Le format d'échange est fixé par l'extension agriculture.

### Les secteurs suivants

Un nouveau secteur entre dans la TOGOSTACK par une proposition d'extension, selon le processus de spécification ; l'extension reprend le présent modèle et le gabarit d'extension sectorielle (J1).

## Règles des espaces

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| ESP-01 | DOIT | Chaque espace DOIT désigner son autorité, son opérateur, et les fournisseurs et utilisateurs admis. | Revue | Nouveau |
| ESP-02 | NE DOIT PAS | L'extension d'un espace NE DOIT PAS assouplir une exigence intangible de la TOGOSTACK. | Revue | B4 |
| ESP-03 | DOIT | Chaque espace DOIT imposer un format d'échange unique, avec ses profils nationaux. | Revue | DA-01 |
| ESP-04 | DOIT | Chaque type de donnée de l'espace DOIT relever d'un régime d'accès déclaré au catalogue de l'espace. | Revue | Nouveau |
| ESP-05 | NE DOIT PAS | Une donnée obtenue pour une finalité déclarée NE DOIT PAS être réutilisée pour une autre. | Audit | DAT-08 |
| ESP-06 | DOIT | Le régime d'accès DOIT être appliqué à chaque appel, y compris la vérification de l'accord de la personne quand le régime l'exige. | Test | Nouveau |
| ESP-07 | DOIT | La personne concernée DOIT pouvoir consulter le journal des accès à ses données. | Test | Nouveau |
| ESP-08 | NE DOIT PAS | Un accès d'urgence sans accord préalable NE DOIT PAS être permis si l'extension ne le prévoit pas ; il est journalisé comme tel et contrôlé a posteriori. | Audit | Nouveau |
| ESP-09 | DOIT | L'usage secondaire DOIT porter sur des données pseudonymisées ou agrégées, sauf disposition légale contraire. | Audit | Nouveau |
| ESP-10 | DOIT | Une organisation tierce DOIT être habilitée avant d'accéder à l'espace, par le point d'accès des tiers, avec un certificat de l'autorité désignée. | Audit | DA-02 |
| ESP-11 | DOIT | L'habilitation d'une organisation DOIT être limitée dans le temps et suspendable avec effet immédiat sur tous ses accès. | Test | Nouveau |
| ESP-12 | DOIT | Un logiciel raccordé à l'espace DOIT être certifié et inscrit au catalogue des logiciels conformes, chaque version majeure repassant les tests. | Test | Nouveau |
| ESP-13 | DOIT | Chaque utilisateur d'une organisation habilitée DOIT être identifié individuellement. | Test | SEC-03 |
| ESP-14 | DOIT | Un agent IA d'un acteur tiers DOIT être inscrit au registre des agents IA, rattaché à son organisation et limité à l'espace où elle est admise. | Test | AGT-10 |
| ESP-15 | NE DOIT PAS | Une donnée obtenue dans l'espace NE DOIT PAS servir à entraîner un modèle hors de l'environnement sécurisé et d'une finalité admise. | Audit | AGT-14 |
| ESP-16 | DOIT | Un agent IA qui lit des données de santé d'une personne DOIT être classé de risque élevé. | Revue | B8 |
