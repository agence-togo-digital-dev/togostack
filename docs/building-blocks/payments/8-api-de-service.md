# 8. API de service

## 8.1 Interfaces offertes

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/demandes` | POST | Créer une demande de paiement |
| `/demandes/{reference}` | GET | Lire l'état |
| `/demandes/{reference}/remboursements` | POST | Rembourser |
| `/lots` | POST | Déposer un lot de versements |
| `/lots/{id}` | GET | Suivre un lot |
| `/recus/{reference}` | GET | Lire ou vérifier un reçu |

## 8.2 Interfaces exigées

Du service : une adresse de rappel pour la confirmation signée. Du prestataire : initiation, état, remboursement, relevé quotidien.

## 8.3 Codes d'erreur

`tg_reference_inconnue`, `tg_deja_regle`, `tg_reference_expiree`, `tg_compte_non_conforme`.
