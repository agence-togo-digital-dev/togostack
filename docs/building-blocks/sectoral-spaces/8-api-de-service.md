# 8. API de service

## 8.1 Interfaces offertes

| Interface | Rôle |
|---|---|
| API FHIR de l'espace santé | Lecture et écriture des ressources ; standard cité, profil togolais à publier |
| `$summary` (International Patient Summary) | Lecture du résumé du patient |
| `/acteurs` (GET) | Catalogue public des acteurs et logiciels certifiés |
| `/acces` (GET) | Journal des accès, pour la personne concernée |
| `/accords` (GET, PUT) | Accords et oppositions de la personne |

## 8.2 Interfaces exigées

Des logiciels certifiés : client FHIR conforme au profil ; alimentation du résumé ; transmission des événements d'accès.

## 8.3 Codes d'erreur

Ceux de FHIR (`OperationOutcome`). Codes propres : `tg_acteur_non_certifie`, `tg_opposition_du_patient`, `tg_acces_urgence_requis`.
