# 1. Historique des versions

| Version | Date | Auteur | Nature des modifications |
|---|---|---|---|
| 0.1 | 19 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Première rédaction : modèle de fédération TogoConnect, ANID fournisseur d'identité fondationnel, fournisseurs dérivés, sécurisation par mTLS |
| 0.2 | 19 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Arbitrages intégrés : raccordement de l'ANID par fournisseur d'identité et par le RSIA, référentiel des niveaux de garantie fixé par le régulateur avec l'ANCy, identifiant dérivé par secteur, maintien des quatre modules (mandat, agents IA, hors ligne, fournisseur externe) |
| 0.3 | 19 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Mise en conformité avec le modèle de fiche : exigences communes déplacées vers le socle commun, identifiants préfixés `IDN-`, section « dépendances », diagramme des entités, convention de nommage, JSON Schema et fichier OpenAPI |
| 0.4 | 19 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Alignement sur la documentation de TogoConnect transmise par l'ATD : niveaux `eidas1` à `eidas3`, points d'accès existants, tableau des écarts et trajectoire. Ajout des bonnes pratiques : facteurs d'authentification et deux facteurs, sessions et élévation du niveau, lutte contre la fraude, récupération d'accès, durcissement des jetons |
| 0.5 | 22 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Ajout de la correspondance entre secteurs, des personnes morales et des agents IA sans usager. Secret partagé interdit pour tous, avec une date limite de migration. Longueur du mot de passe selon le nombre de facteurs. Disponibilité cible portée à [99,9 %]. Dépendances complétées, liste des outils MCP, schémas et fichier OpenAPI mis à jour. Exigences retirées car déjà portées par le socle commun ou par une autre exigence : IDN-FED-06, IDN-SRV-02, IDN-SRV-03, IDN-HLG-02, IDN-DER-04 ; leurs numéros ne sont pas réattribués |
| 1.0 | 22 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Passage en version 1.0 validée |

## Circuit de validation prévu

| Étape | Acteur | Objet |
|---|---|---|
| Revue technique | ATD, ANID | Faisabilité, cohérence avec TogoConnect et l'e-ID existants |
| Avis sécurité | ANCy, CDA | Profil mTLS, profils de certificats, niveaux de garantie |
| Avis protection des données | IPDCP | Identité pivot, identifiants dérivés, correspondance entre secteurs, consentement, journaux |
| Adoption | [instance à désigner] | Publication dans le GitBook de la TOGOSTACK |
