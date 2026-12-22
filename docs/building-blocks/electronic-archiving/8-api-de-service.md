# 8. API de service

## 8.1 Interfaces offertes

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/versements` | POST | Verser |
| `/versements/{id}` | GET | Lire l'attestation de prise en charge |
| `/archives` | GET | Rechercher |
| `/archives/{id}` | GET | Obtenir une copie et son attestation d'intégrité |
| `/archives/{id}/gel` | PUT, DELETE | Poser ou lever un gel |
| `/eliminations` | POST | Proposer une élimination |

## 8.2 Interfaces exigées

De la brique Signature : horodatage et vérification.

## 8.3 Codes d'erreur

`tg_format_refuse`, `tg_empreinte_non_conforme`, `tg_archive_gelee`.
