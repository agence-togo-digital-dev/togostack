# Brique Archivage

> **Statut :** projet, version 0.1, 20 décembre 2026. Premier jet ; ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Archivage permet à toute administration de conserver ses documents et ses preuves numériques aussi longtemps que la loi l'exige, et de démontrer qu'ils n'ont pas été modifiés.

## Fiche d'identité

| | |
|---|---|
| **Code** | `ARC` |
| **Opérateur** | [Opérateur technique à désigner] |
| **Autorités de contrôle** | Autorité nationale des archives, IPDCP, ANCy |
| **Version** | 0.1 |
| **Dépend de** | Signature électronique, Identité, Registres et référentiels |
| **Utilisée par** | Démarches, Signature, Échange de données, Espaces sectoriels, Concepteur d'agents |

## Choix d'architecture

1. **Deux étages distincts.** Les documents vivants restent dans la gestion documentaire de chaque administration ; les documents figés sont versés dans un système d'archivage mutualisé, à valeur de preuve.
2. **Le sort d'un document est fixé dès l'origine** : chaque versement porte ses métadonnées, sa durée de conservation et son sort final.
3. **L'intégrité se prouve dans le temps** : empreintes, horodatage, renouvellement périodique des scellements.
