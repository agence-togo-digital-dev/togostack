# 8. API de service

## 8.1 Interfaces offertes

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/indicateurs` | GET | Rechercher dans le référentiel |
| `/indicateurs/{id}` | GET | Lire une définition |
| `/indicateurs/{id}/valeurs` | GET | Lire les valeurs, par période et dimension |
| `/tableaux` | GET | Lister les tableaux de bord accessibles |
| `/seuils` | POST, GET | Gérer les seuils d'alerte |
| Diffusion SDMX | — | Standard cité, non redécrit |

## 8.2 Interfaces exigées

De la brique Lac : lecture des produits.

## 8.3 Codes d'erreur

`tg_valeur_masquee`, `tg_indicateur_inconnu`, `tg_dimension_non_admise`.
