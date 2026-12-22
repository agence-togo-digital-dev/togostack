# 5. Exigences transversales

## 5.1 Exigences du socle commun applicables

| Domaine du socle | Applicable | Précision |
|---|---|---|
| Tous les domaines | Oui | |
| Sécurité des échanges (SOC-SEC) | Oui | Le RSIA est le moyen par lequel les autres briques satisfont SOC-SEC-01 entre organismes |
| Protection des données (SOC-DON) | Oui | La brique met en œuvre SOC-DON-04. Elle va plus loin : la convention est exigée même sans donnée personnelle (ECH-ACC-01) |
| Inclusion (SOC-INC) | Sans objet | Aucun écran destiné aux usagers |

## 5.2 Exigences propres à la brique

| Id | Exigence | Niveau |
|---|---|---|
| ECH-EXT-01 | Les composants centraux visent une disponibilité de [99,5 %]. | OBLIGATOIRE |
| ECH-EXT-02 | L'indisponibilité des composants centraux n'interrompt pas les échanges en cours entre membres pendant [durée de validité de la configuration]. | OBLIGATOIRE |
| ECH-EXT-03 | Chaque message est signé par le membre émetteur et horodaté. | OBLIGATOIRE |
| ECH-EXT-04 | Les journaux de messages sont conservés [durée] par chaque partie. | OBLIGATOIRE |
| ECH-EXT-05 | Le contenu des messages ne transite ni n'est conservé par les composants centraux. | OBLIGATOIRE |
| ECH-EXT-06 | Les environnements de test et de production utilisent des chaînes de certificats distinctes. | OBLIGATOIRE |
| ECH-EXT-07 | L'environnement de test ne contient que des données fictives. | OBLIGATOIRE |
