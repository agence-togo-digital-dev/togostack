# 8. API de service

## 8.1 Interfaces offertes

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/produits` | GET | Lister les produits accessibles |
| `/produits/{id}/contrat` | GET | Lire le contrat |
| `/produits/{id}/donnees` | GET | Lire les données, avec filtres et pagination |
| `/produits/{id}/qualite` | GET | Lire les derniers contrôles |
| `/alimentations` | POST | Déposer un lot, pour une source |
| Accès SQL | — | Requêtes, pour les utilisateurs habilités |

## 8.2 Interfaces exigées

Des sources : un service d'extraction sur le RSIA, ou un dépôt de fichiers signé.

## 8.3 Codes d'erreur

`tg_contrat_rompu`, `tg_usage_non_autorise`, `tg_plafond_depasse`.
