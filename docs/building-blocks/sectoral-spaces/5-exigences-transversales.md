# 5. Exigences transversales

## 5.1 Exigences du socle commun applicables

| Domaine du socle | Applicable | Précision |
|---|---|---|
| Tous les domaines | Oui | |
| Authentification (SOC-AUT) | Oui | Niveau substantiel au minimum (SOC-AUT-04) |
| Protection des données (SOC-DON) | Oui | L'identifiant dérivé est celui du secteur : il est le même pour tous les acteurs de l'espace |

## 5.2 Exigences propres à la brique

| Id | Exigence | Niveau |
|---|---|---|
| ESP-EXT-01 | Les données de l'espace sont classées `sensible` et hébergées sur le territoire national. | OBLIGATOIRE |
| ESP-EXT-02 | Les données sont chiffrées au repos et en transit ; les clés sont sous le contrôle de [instance à désigner]. | OBLIGATOIRE |
| ESP-EXT-03 | Aucune donnée nominative ne sort de l'espace, hors échange avec un acteur certifié pour la prise en charge de la personne. | OBLIGATOIRE |
| ESP-EXT-04 | L'espace vise une disponibilité de [99,9 %]. | OBLIGATOIRE |
| ESP-EXT-05 | Chaque espace retient un standard d'échange ouvert propre à son secteur ; pour la santé, FHIR R4 ou supérieur. | OBLIGATOIRE |
| ESP-EXT-06 | Les terminologies du secteur sont publiées dans l'espace et versionnées. | OBLIGATOIRE |
