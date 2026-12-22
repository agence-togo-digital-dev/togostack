# Brique Lac et produits de données

> **Statut :** projet, version 0.1, 20 décembre 2026. Premier jet, à caler sur la mission de politique nationale de la donnée ; ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Lac et produits de données permet de rassembler des données venues de plusieurs administrations et de les mettre à disposition sous forme de produits préparés, documentés et tenus dans le temps.

## Fiche d'identité

| | |
|---|---|
| **Code** | `LAC` |
| **Opérateur** | [ATD — à confirmer] |
| **Autorités de contrôle** | [Instance nationale de gouvernance de la donnée], IPDCP, ANCy |
| **Version** | 0.1 |
| **Dépend de** | Catalogue des données, Échange de données, Registres et référentiels |
| **Utilisée par** | Décisionnel, Concepteur d'agents, Espaces sectoriels, administrations et chercheurs |

## Choix d'architecture

1. **Le produit de données est l'unité de travail.** Un produit a un responsable, un contrat (schéma, qualité, fréquence) et des utilisateurs connus ; un dépôt brut n'est pas un produit.
2. **Trois zones étanches** : brute, préparée, produit. Les données personnelles sont pseudonymisées à l'entrée de la zone préparée.
3. **Le calcul vient à la donnée**, sur un hébergement national ; la donnée ne sort pas pour être traitée.
