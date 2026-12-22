# 5. Exigences transversales

## 5.1 Exigences du socle commun applicables

| Domaine du socle | Applicable | Précision |
|---|---|---|
| Tous les domaines | Oui | |
| Authentification des usagers (SOC-AUT) | Oui | Le signataire est toujours authentifié par TogoConnect |
| Sécurité des échanges (SOC-SEC) | Oui | SOC-SEC-06 s'applique aux clés de signature |

## 5.2 Exigences propres à la brique

| Id | Exigence | Niveau |
|---|---|---|
| SIG-EXT-01 | Les formats de signature sont PAdES pour les PDF, XAdES ou JAdES pour les données. | OBLIGATOIRE |
| SIG-EXT-02 | Les clés de signature et de cachet sont générées et utilisées dans un module matériel de sécurité. | OBLIGATOIRE |
| SIG-EXT-03 | Le document à signer ne quitte pas le service demandeur : seule son empreinte est transmise. | RECOMMANDÉ |
| SIG-EXT-04 | Toute signature de niveau avancé ou qualifié est horodatée (RFC 3161). | OBLIGATOIRE |
| SIG-EXT-05 | Le service de vérification vise une disponibilité de [99,5 %]. | OBLIGATOIRE |
| SIG-EXT-06 | La liste de confiance est publiée dans un format lisible par machine et signée. | OBLIGATOIRE |
