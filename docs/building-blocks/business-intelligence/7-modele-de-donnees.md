# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    PRODUIT_DE_DONNEES ||--o{ INDICATEUR : alimente
    INDICATEUR ||--|{ VERSION_DE_DEFINITION : "defini par"
    INDICATEUR }o--o{ DIMENSION : "decoupe selon"
    INDICATEUR ||--o{ VALEUR : produit
    INDICATEUR ||--o{ SEUIL : surveille
    TABLEAU_DE_BORD }o--|{ INDICATEUR : presente
    SEUIL ||--o{ ALERTE : declenche
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Indicateur, définition | Responsable d'indicateur | Oui, référentiel |
| Valeur | Calculée à partir du produit | Oui |
| Tableau de bord | Son concepteur | Oui |
| Produit de données | Brique Lac | Non |

## 7.3 Objets

**Indicateur**

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_indicateur` | chaîne | toujours | Identifiant |
| `libelle`, `definition` | chaîne | toujours | |
| `formule` | chaîne | toujours | Calcul, dans le langage du référentiel |
| `produit_source` | chaîne | toujours | Produit de données |
| `unite`, `frequence` | chaîne | toujours | |
| `dimensions` | liste | toujours | Axes de découpage admis |
| `responsable` | chaîne | toujours | Fonction désignée |
| `classification` | chaîne | toujours | Niveau du catalogue |
| `version` | chaîne | toujours | |

**Valeur** : `id_indicateur`, `version`, `periode`, `dimensions`, `valeur`, `masquee` (booléen), `date_calcul`.
