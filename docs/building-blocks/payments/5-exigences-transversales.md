# 5. Exigences transversales

## 5.1 Exigences du socle commun applicables

| Domaine du socle | Applicable | Précision |
|---|---|---|
| Tous les domaines | Oui | |
| Protection des données (SOC-DON) | Oui | Un numéro de compte ou de téléphone de paiement est une donnée personnelle |
| Usage par les agents IA (SOC-IA) | Oui | Tout paiement est un acte à fort enjeu au sens de SOC-IA-04 |

## 5.2 Exigences propres à la brique

| Id | Exigence | Niveau |
|---|---|---|
| PAI-EXT-01 | La brique ne conserve ni numéro de carte ni code secret. | OBLIGATOIRE |
| PAI-EXT-02 | Les messages échangés avec les prestataires suivent la norme ISO 20022 lorsque le prestataire la prend en charge. | RECOMMANDÉ |
| PAI-EXT-03 | Une même demande ne peut être réglée deux fois ; un rejeu technique n'a aucun effet. | OBLIGATOIRE |
| PAI-EXT-04 | La brique vise une disponibilité de [99,9 %]. | OBLIGATOIRE |
| PAI-EXT-05 | La panne d'un prestataire n'empêche pas le paiement par un autre. | OBLIGATOIRE |
| PAI-EXT-06 | Les frais à la charge de l'usager sont affichés avant confirmation. | OBLIGATOIRE |
