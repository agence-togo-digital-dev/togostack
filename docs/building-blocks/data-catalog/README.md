# Brique Catalogue et gouvernance des données

> **Statut :** projet, version 0.1, 20 décembre 2026. Premier jet, à caler sur la mission de politique nationale de la donnée ; ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Catalogue et gouvernance des données permet de savoir quelles données l'État détient, qui en répond, à quel niveau elles sont protégées et comment y accéder.

## Fiche d'identité

| | |
|---|---|
| **Code** | `CAT` |
| **Opérateur** | [ATD — à confirmer] |
| **Autorités de contrôle** | Régulateur de la digitalisation de l'État, IPDCP, [instance nationale de gouvernance de la donnée] |
| **Version** | 0.1 |
| **Dépend de** | Identité, Échange de données, Registres et référentiels |
| **Utilisée par** | Lac et produits de données, Décisionnel, Espaces sectoriels, Archivage, Concepteur d'agents |

## Choix d'architecture

1. **Tout jeu de données de l'État est décrit au catalogue**, y compris ceux qui ne sont pas ouverts : la description est publique, la donnée reste protégée.
2. **Une classification unique à quatre niveaux** commande les règles d'accès, d'hébergement et d'usage par l'IA.
3. **Chaque jeu de données a un responsable nommé** et un intendant qui en tient la qualité.
