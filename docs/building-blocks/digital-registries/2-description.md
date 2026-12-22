# 2. Description

## 2.1 Objet

Désigner les registres de référence, les faire connaître, fixer le contrat que chacun respecte, limiter chaque réponse à ce qui est nécessaire, et publier les référentiels communs.

## 2.2 Différence avec la brique GovStack correspondante

La brique Digital Registries de GovStack décrit un outil générique pour créer des registres. La présente fiche fixe d'abord une règle de gouvernance — qui tient quoi — puis le contrat d'interface ; l'outil reste au choix de chaque teneur. Elle ajoute les réponses graduées, là où GovStack prévoit surtout la lecture d'un enregistrement.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Teneur de registre** | Tient le registre, répond de sa qualité |
| **Coordinateur (ATD)** | Tient la liste des registres de référence et les référentiels communs |
| **Consommateur** | Administration ou service qui interroge un registre, dans la limite de son droit d'accès |
| **Personne concernée** | Consulte ses données et demande leur rectification |

## 2.4 Vue d'ensemble

| Registre de référence | Teneur pressenti | État |
|---|---|---|
| Personnes | ANID | En service (e-ID) |
| État civil | [ministère compétent] | [à recenser] |
| Entreprises | [CFE, OTR] | [à recenser] |
| Foncier | [à recenser] | [à recenser] |
| Véhicules et permis | [ministère des transports] | [à recenser] |
| Agents publics | [fonction publique] | [à recenser] |
| Registres sectoriels (santé, agriculture…) | Ministère sectoriel | Voir brique Espaces sectoriels |

| Référentiel commun | Teneur pressenti |
|---|---|
| Découpage territorial (régions, préfectures, communes, cantons) | [ministère de l'administration territoriale, INSEED] |
| Administrations et organismes publics | [ATD] |
| Secteurs (pour l'identifiant dérivé) | ATD |
| Démarches et services | ATD |

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Échange de données** | Le transport des interrogations et des événements, la signature des messages | Les codes des administrations |
| **Identité** | L'identifiant dérivé, la correspondance entre secteurs, l'authentification des usagers et des agents IA | La nomenclature des secteurs, les codes des administrations et des lieux, la qualité de représentant légal d'une personne morale |
| **Signature électronique** | La signature des saisies faites hors ligne, une fois la connexion revenue ; le cachet des actes et des attestations | Rien |
| **Catalogue des données** | Les niveaux de classification | La description de chaque registre, reprise automatiquement |
| **Concepteur d'agents et de MCP** | Les règles communes des serveurs MCP | Les outils de lecture des registres |

## 2.6 Hors périmètre

* Enrôlement des personnes (ANID).
* Données d'analyse et statistiques (briques Lac et Décisionnel).
* Dossiers de démarches (brique Démarches).
