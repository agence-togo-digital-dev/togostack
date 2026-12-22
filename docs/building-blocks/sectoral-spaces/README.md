# Brique Espaces sécurisés sectoriels

> **Statut :** projet, version 0.1, 20 décembre 2026. Premier jet, illustré par l'espace santé ; ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Espaces sécurisés sectoriels permet aux acteurs d'un secteur, publics et privés, de partager des données sensibles dans un cadre commun, autour des registres de référence du secteur.

## Fiche d'identité

| | |
|---|---|
| **Code** | `ESP` |
| **Opérateur** | Ministère sectoriel pour la gouvernance ; opérateur technique [ATD — à confirmer] |
| **Autorités de contrôle** | Régulateur de la digitalisation de l'État, IPDCP, ANCy |
| **Version** | 0.1 |
| **Dépend de** | Identité, Échange de données, Signature, Registres, Catalogue des données, Archivage |
| **Utilisée par** | Acteurs du secteur, Démarches, Lac et produits de données, Concepteur d'agents |

## Choix d'architecture

1. **Un espace par secteur, sur un même modèle.** Chaque espace héberge les registres de référence du secteur et un socle de données partagées ; le ministère sectoriel le gouverne.
2. **Des acteurs certifiés.** Un acteur externe, public ou privé, n'accède à l'espace qu'après certification, sur un réseau privé avec authentification mutuelle.
3. **Un standard d'échange par secteur.** Pour la santé : FHIR.
