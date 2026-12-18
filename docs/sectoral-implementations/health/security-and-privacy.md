# Sécurité et confidentialité : Santé

Les données de santé relèvent du niveau le plus sensible des données personnelles et sont soumises au contrôle de l'IPDCP, de l'ANCy et aux règles des [Espaces de données sectoriels](../framework.md).

| Garantie | Application dans l'espace santé |
|---|---|
| Hébergement et sensibilité | Les données de santé sont classées au niveau `Restreint`, chiffrées au repos et hébergées au Togo conformément à la loi n° 2019-014 (`SEC-06`, `DAT-12`, `DAT-13`). |
| Consentement et journal des accès | L'accord du patient est vérifié à chaque accès ([Consentement](../../building-blocks/consent/README.md)) ; la personne concernée peut consulter le journal des accès à ses données (`ESP-06`, `ESP-07`). |
| Accès des tiers et certificats | Tout acteur tiers accède individuellement avec certificat client révocable via TLS mutuel ; l'autorité délivrant et révoquant les certificats reste à fixer (`DA-23`, `ESP-10`, `ESP-13`). |
| Agents IA sur les données de santé | Tout agent IA qui lit des données de santé d'une personne est classé de risque élevé (`ESP-16`) ; aucune donnée de l'espace ne sert à entraîner un modèle hors environnement sécurisé et finalité admise (`ESP-15`). |
| Séparation soin et analyse | Les traitements statistiques ou de recherche portent sur des données pseudonymisées ou agrégées dans un environnement sécurisé sans extraction (`ESP-09`). |

[Retour à l'extension Santé](README.md)
