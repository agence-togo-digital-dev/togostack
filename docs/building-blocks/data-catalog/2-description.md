# 2. Description

## 2.1 Objet

Décrire les jeux de données, les classer, désigner leurs responsables, instruire les demandes d'accès et suivre leur qualité.

## 2.2 Différence avec la brique GovStack correspondante

GovStack ne comporte pas de brique de catalogue. La présente fiche s'appuie sur le profil DCAT-AP et sur les pratiques de gouvernance des données.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Responsable de données** | Autorité qui répond d'un jeu de données et décide de son ouverture |
| **Intendant de données** | Agent qui décrit le jeu, en suit la qualité, traite les demandes |
| **Opérateur du catalogue** | Tient l'outil, contrôle la complétude |
| **Demandeur** | Administration, chercheur, entreprise ou agent IA qui cherche une donnée |
| **Administrateur ministériel des données** | Coordonne les intendants d'un ministère |

## 2.4 Vue d'ensemble

```
 Sources                         Catalogue                       Usages
 Registres (REG)        ──►  description, classification  ──►  Recherche
 Services du RSIA (ECH) ──►  responsable, qualité         ──►  Demande d'accès
 Produits de données (LAC) ► conditions d'accès           ──►  Agents IA (MCP)
 Espaces sectoriels (ESP) ─► lignage                      ──►  Portail des données ouvertes
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Échange de données** | La liste des services publiés | Rien |
| **Registres** | La liste des registres de référence, les codes des administrations | Leur description publique |
| **Lac et produits de données** | Les descriptions et mesures de qualité des produits | La classification à appliquer |
| **Espaces sectoriels** | La description des jeux de données de chaque espace | Rien |
| **Identité** | L'authentification des intendants et des demandeurs | Rien |

## 2.6 Hors périmètre

* Stockage des données elles-mêmes.
* Catalogue technique des services du RSIA, tenu par la cellule RSIA et repris ici.
* Contenu de la politique nationale de la donnée, que la brique applique.
