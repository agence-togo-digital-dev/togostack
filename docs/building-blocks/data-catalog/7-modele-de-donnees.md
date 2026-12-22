# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    ADMINISTRATION ||--o{ JEU_DE_DONNEES : detient
    JEU_DE_DONNEES ||--|{ DISTRIBUTION : "accessible par"
    JEU_DE_DONNEES ||--|{ CHAMP : decrit
    CHAMP }o--o| TERME_DU_GLOSSAIRE : "defini par"
    JEU_DE_DONNEES }o--|| RESPONSABLE : "repond"
    JEU_DE_DONNEES }o--|| INTENDANT : "tient"
    JEU_DE_DONNEES ||--o{ MESURE_DE_QUALITE : affiche
    JEU_DE_DONNEES ||--o{ DEMANDE_D_ACCES : recoit
    JEU_DE_DONNEES }o--o{ JEU_DE_DONNEES : "derive de"
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Fiche de jeu, champs, distributions | Responsable de données | Oui |
| Glossaire | [Instance de gouvernance de la donnée] | Oui |
| Mesure de qualité | Produite par la source ou le lac | Copie |
| Demande d'accès | Demandeur et responsable | Oui |
| Données | Source | Non |

## 7.3 Objets

**Jeu de données** (champs DCAT conservés sous leur nom standard)

| Champ | Type | Présence | Description |
|---|---|---|---|
| `identifier` | chaîne | toujours | Identifiant |
| `title`, `description` | chaîne | toujours | |
| `publisher` | chaîne | toujours | Code de l'administration |
| `accrualPeriodicity` | chaîne | toujours | Fréquence de mise à jour |
| `spatial`, `temporal` | chaîne | si pertinent | Couverture |
| `tg_classification` | chaîne | toujours | `ouverte`, `interne`, `restreinte`, `sensible` |
| `tg_responsable`, `tg_intendant` | chaîne | toujours | Fonctions désignées |
| `tg_base_legale` | chaîne | si données personnelles | |
| `tg_usage_ia` | liste | toujours | `aucun`, `consultation`, `base_de_connaissance`, `entrainement` |
| `tg_secteur` | chaîne | si pertinent | Espace sectoriel de rattachement |

**Demande d'accès** : `id_demande`, `jeu`, `demandeur`, `finalite`, `duree`, `statut` (`deposee`, `en_instruction`, `accordee`, `refusee`), `motif`.
