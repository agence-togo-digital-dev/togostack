# 8. API de service

## 8.1 Interfaces offertes

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/jeux` | GET | Rechercher |
| `/jeux/{identifier}` | GET | Lire une fiche |
| `/jeux/{identifier}/champs` | GET | Lire le dictionnaire |
| `/jeux` | POST | Créer ou mettre à jour une fiche |
| `/demandes-acces` | POST, GET | Déposer et suivre une demande |
| `/glossaire` | GET | Lire le glossaire |
| `/catalogue.rdf` | GET | Export DCAT-AP complet |

## 8.2 Interfaces exigées

Des sources : exposition de leurs métadonnées (services du RSIA, produits du lac).

## 8.3 Codes d'erreur

`tg_fiche_incomplete`, `tg_classification_absente`.
