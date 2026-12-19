# 1. Historique des versions

| Version | Date | Auteur | Nature des modifications |
|---|---|---|---|
| 0.1 | 19 décembre 2026 | [régulateur de la digitalisation de l'État] | Première rédaction : modèle de fédération TogoConnect, ANID fournisseur d'identité fondationnel, fournisseurs dérivés, sécurisation par mTLS |
| 0.2 | 19 décembre 2026 | [régulateur de la digitalisation de l'État] | Arbitrages intégrés : raccordement de l'ANID par fournisseur d'identité et par le RSIA, référentiel des niveaux de garantie fixé par le régulateur avec l'ANCy, identifiant dérivé par secteur, maintien des quatre modules (mandat, agents IA, hors ligne, fournisseur externe) |
| 0.3 | 19 décembre 2026 | [régulateur de la digitalisation de l'État] | Mise en conformité avec le modèle de fiche : exigences communes déplacées vers le socle commun, identifiants préfixés `IDN-`, section « dépendances », diagramme des entités, convention de nommage, JSON Schema et fichier OpenAPI |

## Circuit de validation prévu

| Étape | Acteur | Objet |
|---|---|---|
| Revue technique | ATD, ANID | Faisabilité, cohérence avec TogoConnect et l'e-ID existants |
| Avis sécurité | ANCy, CDA | Profil mTLS, profils de certificats, niveaux de garantie |
| Avis protection des données | IPDCP | Identité pivot, identifiants dérivés, consentement, journaux |
| Adoption | [instance à désigner] | Publication dans le GitBook de la TOGOSTACK |
