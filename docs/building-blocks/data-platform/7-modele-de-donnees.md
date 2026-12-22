# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    SOURCE ||--o{ ALIMENTATION : "collectee par"
    ALIMENTATION ||--o{ TABLE_PREPAREE : nourrit
    TABLE_PREPAREE }o--o{ PRODUIT : compose
    PRODUIT ||--|| CONTRAT : "regi par"
    PRODUIT ||--o{ VERSION : publie
    VERSION ||--o{ CONTROLE_QUALITE : subit
    PRODUIT ||--o{ ACCES : ouvre
    UTILISATEUR ||--o{ ACCES : detient
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Source | Fournisseur de source | Copie en zone brute, durée limitée |
| Table préparée | Opérateur | Oui |
| Produit, contrat, version | Responsable de produit | Oui |
| Table de correspondance | [Instance à désigner] | Non, tenue à part |
| Accès | Responsable de données | Copie des droits accordés au catalogue |

## 7.3 Objets

**Contrat de données**

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_produit` | chaîne | toujours | Identifiant, repris au catalogue |
| `responsable` | chaîne | toujours | Fonction désignée |
| `schema` | objet | toujours | Champs, types, clés |
| `frequence` | chaîne | toujours | Fréquence de mise à jour |
| `regles_qualite` | liste | toujours | Règles contrôlées à chaque version |
| `classification` | chaîne | toujours | Niveau du catalogue |
| `usage_ia` | liste | toujours | Usages autorisés |
| `disponibilite_cible` | nombre | toujours | |
| `sources` | liste | toujours | Jeux de données d'origine |

**Contrôle de qualité** : `id_produit`, `version`, `regle`, `resultat` (`conforme`, `non_conforme`), `mesure`, `horodatage`.
