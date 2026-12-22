# 8. API de service

## 8.1 Interfaces offertes

| Point d'accès | Méthode | Rôle |
|---|---|---|
| API du Cloud Signature Consortium | — | Signature à distance ; standard cité, non redécrit |
| `/demandes` | POST | Créer une demande de signature |
| `/demandes/{id_demande}` | GET | Suivre une demande |
| `/cachets` | POST | Cacheter une empreinte ou un lot |
| `/horodatages` | POST | Horodater (RFC 3161) |
| `/verifications` | POST | Vérifier un document |
| `/liste-de-confiance` | GET | Lire la liste des prestataires |

## 8.2 Interfaces exigées

De la brique Identité : authentification au niveau demandé, avec `acr`, `amr` et `auth_time`.

## 8.3 Codes d'erreur

`tg_niveau_insuffisant`, `tg_certificat_revoque`, `tg_document_modifie`.
