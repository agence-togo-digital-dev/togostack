# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    PRESTATAIRE ||--o{ CERTIFICAT : delivre
    SIGNATAIRE ||--o{ CERTIFICAT : detient
    ORGANISME ||--o{ CERTIFICAT : "detient (cachet)"
    DEMANDE_DE_SIGNATURE ||--|{ SIGNATURE : produit
    CERTIFICAT ||--o{ SIGNATURE : fonde
    SIGNATURE ||--|| HORODATAGE : porte
    LISTE_DE_CONFIANCE ||--|{ PRESTATAIRE : recense
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Certificat, clé | Prestataire de confiance | Clé : dans le module de sécurité |
| Document | Service demandeur | Non |
| Signature | Portée par le document | Non |
| Demande de signature | Brique | Le temps du parcours, puis journal |
| Liste de confiance | CDA | Oui |

## 7.3 Objets

**Demande de signature**

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_demande` | chaîne | toujours | Identifiant |
| `empreinte` | chaîne | toujours | Empreinte du document |
| `format` | chaîne | toujours | `pades`, `xades`, `jades` |
| `niveau` | chaîne | toujours | `simple`, `avance`, `qualifie` |
| `signataires` | liste | toujours | Identifiants dérivés, dans l'ordre |
| `statut` | chaîne | toujours | `en_attente`, `signe`, `refuse`, `expire` |

**Résultat de vérification** : `valide`, `signataire`, `date_signature`, `niveau`, `etat_certificat`, `motif`.
