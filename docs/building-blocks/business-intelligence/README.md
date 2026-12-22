# Brique Décisionnel et tableaux de bord

> **Statut :** projet, version 0.1, 20 décembre 2026. Premier jet ; ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Décisionnel et tableaux de bord permet aux décideurs, aux agents publics et aux citoyens de suivre l'action publique à partir d'indicateurs définis une seule fois.

## Fiche d'identité

| | |
|---|---|
| **Code** | `DEC` |
| **Opérateur** | [ATD — à confirmer], avec l'INSEED pour la statistique officielle |
| **Autorités de contrôle** | [Instance nationale de gouvernance de la donnée], IPDCP |
| **Version** | 0.1 |
| **Dépend de** | Lac et produits de données, Catalogue des données, Identité |
| **Utilisée par** | Cabinets, directions, collectivités, public, Concepteur d'agents |

## Choix d'architecture

1. **Un indicateur a une seule définition**, tenue dans un référentiel commun et réutilisée par tous les tableaux de bord.
2. **Les tableaux de bord ne lisent que des produits de données** : aucun branchement direct sur une base de production.
3. **Aucun résultat ne permet de reconnaître une personne** : le secret statistique s'applique à tout affichage.
