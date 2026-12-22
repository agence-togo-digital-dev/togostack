# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    SERVICE ||--o{ DEMANDE_DE_PAIEMENT : emet
    DEMANDE_DE_PAIEMENT ||--o{ OPERATION : "reglee par"
    PRESTATAIRE ||--o{ OPERATION : execute
    OPERATION ||--o| RECU : produit
    OPERATION ||--o| ECRITURE : "rapprochee a"
    OPERATION ||--o| REMBOURSEMENT : annule
    LOT ||--|{ VERSEMENT : regroupe
    VERSEMENT ||--o{ OPERATION : "execute par"
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Demande de paiement, opération, reçu | Brique | Oui |
| Lot, versement | Service ordonnateur | Oui |
| Compte du payeur ou du bénéficiaire | Prestataire de paiement | Forme masquée seulement |
| Écriture comptable | [Trésor public] | Référence |

## 7.3 Objets

**Demande de paiement**

| Champ | Type | Présence | Description |
|---|---|---|---|
| `reference` | chaîne | toujours | Référence de paiement |
| `service`, `id_dossier` | chaîne | toujours | Origine |
| `montant`, `devise` | nombre, chaîne | toujours | Devise : `XOF` |
| `objet` | chaîne | toujours | Libellé lisible |
| `echeance` | date | toujours | Date limite |
| `statut` | chaîne | toujours | `en_attente`, `regle`, `expire`, `annule`, `rembourse` |

**Versement** : `id_versement`, `lot`, `beneficiaire` (identifiant dérivé), `montant`, `objet`, `canal`, `statut` (`en_attente`, `verse`, `echec`), `motif`.
