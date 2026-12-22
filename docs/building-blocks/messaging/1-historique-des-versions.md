# 1. Historique des versions

| Version | Date | Auteur | Nature des modifications |
|---|---|---|---|
| 0.1 | 20 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Première rédaction |
| 0.2 | 22 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Contradiction levée entre l'effacement des messages (NOT-EXT-03) et la boîte de réception (NOT-BAL-01) : le système d'envoi efface, la boîte garde. Ajout de la correspondance entre secteurs, des messages aux personnes morales, des agents IA sans usager et de la liste des outils MCP. Origine du numéro par défaut corrigée (NOT-PRF-04), la brique ne recevant pas le NIU. Dépendances complétées. Schémas JSON et fichier OpenAPI produits |
| 1.0 | 22 décembre 2026 | ATD, régulateur de la digitalisation de l'État | Passage en version 1.0 validée |

## Circuit de validation prévu

| Étape | Acteur | Objet |
|---|---|---|
| Revue technique | ATD, opérateurs de télécommunications | Canaux, expéditeurs |
| Avis sécurité | ANCy | Expéditeurs, lutte contre l'hameçonnage, protection de la boîte de réception |
| Avis protection des données | IPDCP | Coordonnées, préférences, durées de conservation, correspondance entre secteurs |
| Avis juridique | Ministère de la Justice, ARCEP | Notification à valeur de preuve |
| Adoption | [instance à désigner] | Publication dans le GitBook |
