# Architecture sectorielle : Santé

L'espace de données de la santé laisse chaque formation sanitaire libre de son logiciel médical tout en imposant un format d'échange unique et un dépôt central partagé.

| Choix structurant | Portée |
|---|---|
| Liberté du logiciel local, format commun imposé | Chaque formation sanitaire publique ou privée choisit son logiciel de dossier médical ; l'État certifie la conformité au format `FHIR` (`DA-01`, `ESP-03`, `ESP-12`). |
| Dépôt central du dossier | Composant propre à l'extension santé qui tient la copie de référence partagée des informations du patient (`B13`). |
| Séparation de deux usages | L'usage direct (soin) et l'usage secondaire (statistique, pilotage, recherche) ont des droits, des traces et des environnements distincts (`ESP-09`). |
| Existant recensé | `DHIS2` pour les données sanitaires agrégées, dossier patient électronique en pilote, système d'information hospitalier de cinq hôpitaux et `INAM` raccordée au `RSIA` (`A8`). |

La spécification détaillée complète de l'extension santé sera publiée ultérieurement sur cette page selon le [gabarit d'extension sectorielle](../template.md).

[Retour à l'extension Santé](README.md)
