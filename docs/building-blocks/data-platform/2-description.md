# 2. Description

## 2.1 Objet

Collecter, préparer, publier un produit de données, en garantir la qualité et en contrôler l'accès.

## 2.2 Différence avec la brique GovStack correspondante

GovStack ne comporte pas de brique équivalente. La présente fiche s'inspire des architectures de type « lakehouse » et de l'approche par produits de données.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Opérateur de la plateforme** | Exploite stockage, calcul et outils |
| **Fournisseur de source** | Administration qui alimente le lac |
| **Responsable de produit** | Répond du produit et de son contrat |
| **Utilisateur** | Analyste, chercheur, application ou agent IA |
| **Responsable de données** | Autorise l'usage de sa source (brique Catalogue) |

## 2.4 Vue d'ensemble

```
 Sources               Zone brute        Zone préparée         Zone produit
 Registres, RSIA  ──►  copie fidèle ──►  nettoyage,       ──►  produits sous contrat ──► DEC
 Fichiers, capteurs    accès fermé       pseudonymisation      accès selon classification  CAG
                                         référentiels communs                               API
                            description, qualité et lignage publiés au catalogue (CAT)
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Catalogue** | La classification et les accès accordés | Descriptions, qualité et lignage des produits |
| **Échange de données** | La collecte auprès des sources | Rien |
| **Registres** | Les référentiels communs | Rien |
| **Identité** | L'authentification des utilisateurs | Rien |
| **Décisionnel, Concepteur d'agents** | Rien | Les produits |

## 2.6 Hors périmètre

* Interrogation unitaire d'un registre au cours d'une démarche (briques Registres et Échange).
* Données `sensible`, traitées dans les espaces sécurisés sectoriels.
* Tableaux de bord (brique Décisionnel).
