# 5. Exigences transversales

## 5.1 Exigences du socle commun applicables

| Domaine du socle | Applicable | Précision |
|---|---|---|
| Tous les domaines | Oui | |
| Protection des données (SOC-DON) | Oui | Les durées de conservation sont décrites en 6.7, l'usage des identifiants en 6.8 |
| Inclusion (SOC-INC) | Oui | La brique met en œuvre la voix et les langues nationales visées par SOC-INC-02 |

## 5.2 Exigences propres à la brique

| Id | Exigence | Niveau |
|---|---|---|
| NOT-EXT-01 | Un message envoyé par SMS, voix, courriel ou messagerie ne contient aucune donnée sensible ni aucun NIU. | OBLIGATOIRE |
| NOT-EXT-02 | Aucun message ne demande un mot de passe ou un code ; un lien ne mène qu'à un domaine officiel publié. | OBLIGATOIRE |
| NOT-EXT-03 | Le système d'envoi efface le contenu des messages et les coordonnées utilisées après [durée] ; il ne conserve que le suivi de remise. Cette règle ne s'applique pas à la boîte de réception (6.7). | OBLIGATOIRE |
| NOT-EXT-04 | La brique vise une disponibilité de [99,5 %] et la remise d'un message prioritaire sous [1] minute. | OBLIGATOIRE |
| NOT-EXT-05 | La brique s'appuie sur au moins deux fournisseurs pour le SMS. | RECOMMANDÉ |
