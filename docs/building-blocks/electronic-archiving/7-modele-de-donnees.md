# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    SERVICE_VERSANT ||--o{ VERSEMENT : effectue
    VERSEMENT ||--|{ PAQUET_D_ARCHIVE : produit
    PAQUET_D_ARCHIVE ||--|{ DOCUMENT : contient
    PAQUET_D_ARCHIVE ||--|{ PREUVE : porte
    REGLE_DE_CONSERVATION ||--o{ PAQUET_D_ARCHIVE : gouverne
    PAQUET_D_ARCHIVE ||--o{ EVENEMENT : journalise
    PAQUET_D_ARCHIVE ||--o| GEL : suspend
    PAQUET_D_ARCHIVE ||--o| ELIMINATION : termine
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Document, paquet d'archive | Service versant | Oui |
| Preuve, événement | Brique | Oui |
| Règle de conservation | Autorité des archives | Copie de référence |
| Attestation d'élimination | Service versant, autorité des archives | Oui, sans limite de durée |

## 7.3 Objets

**Métadonnées de versement**

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_versement` | chaîne | toujours | Identifiant |
| `service_versant` | chaîne | toujours | Code de l'administration |
| `type_document` | chaîne | toujours | Code du référentiel de conservation |
| `date_creation`, `date_cloture` | date | toujours | |
| `duree_conservation` | durée | toujours | ISO 8601 |
| `sort_final` | chaîne | toujours | `elimination`, `conservation_definitive`, `tri` |
| `confidentialite` | chaîne | toujours | Niveau de la classification du catalogue des données |
| `personne_concernee` | chaîne | si pertinent | Identifiant dérivé |

**Preuve** : `empreinte`, `algorithme`, `horodatage`, `scellement`.
