# Brique Concepteur d'agents et de MCP

> **Statut :** projet, version 0.1, 20 décembre 2026. Premier jet, à caler sur le cadrage du marché de la suite d'agents IA ; ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Concepteur d'agents et de MCP permet à une administration de construire un agent IA, de le relier aux autres briques par des serveurs MCP, de l'évaluer, de le mettre en service et de le superviser.

## Fiche d'identité

| | |
|---|---|
| **Code** | `CAG` |
| **Opérateur** | [ATD — à confirmer], avec le Togo AI Lab [rôle à préciser] |
| **Autorités de contrôle** | Régulateur de la digitalisation de l'État, IPDCP, ANCy |
| **Version** | 0.1 |
| **Dépend de** | Identité, Échange de données, Démarches, Notification, Archivage, Catalogue, Lac et produits de données |
| **Utilisée par** | Administrations qui offrent un agent ; usagers et agents publics, par tous les canaux |

## Choix d'architecture

1. **Un agent est déclaré, pas bricolé.** Sa mission, ses outils, ses connaissances et ses limites figurent dans une fiche ; il est enregistré auprès de TogoConnect et porte un certificat.
2. **Les briques s'ouvrent aux agents par des serveurs MCP.** Un agent n'a d'autre moyen d'agir que les outils qui lui sont attribués.
3. **Une passerelle de modèles.** Les agents n'appellent pas un modèle directement : la passerelle choisit le modèle admis pour le niveau de classification des données, et permet d'en changer.
