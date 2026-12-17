# 8. Exigences transversales spécifiques — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

La brique hérite des exigences applicables de togostack-cfr et togostack-cfr-ia. Les obligations communes ne sont pas redéfinies ici. Les précisions suivantes concernent exclusivement le rôle d'intermédiaire.

| Réf. | Niveau | Précision | Origine | Vérification |
|---|---|---|---|---|
| CR-01 | DOIT | Le transport utilise des interfaces et formats standardisés ; les protocoles internes restent libres. | G §5.1 | Revue / test |
| CR-02 | DOIT | Le médiateur ne transforme pas une opération non idempotente en opération supposée idempotente ; aucune relance automatique d'écriture sans garantie documentée. | G §5.1, précision TG | Test |
| CR-03 | DOIT | Les échanges synchrones et les notifications asynchrones ont des contrats distincts ; les callbacks utilisent des interfaces documentées. | G §5.1 | Revue |
| CR-04 | DOIT | Les métriques d'exploitation sont accessibles par une interface d'administration protégée. | G §5.2 | Test |
| CR-05 | DOIT | Les secrets, jetons et contenus sensibles ne figurent pas dans les journaux de supervision ; les éventuelles preuves contenant des données sont protégées et soumises à une politique de conservation. | TG / SEC, données | Audit |
| CR-06 | DOIT | Les objectifs de disponibilité, débit, latence ajoutée, reprise et conservation sont définis par classe de service avant mise en production. | TG / B9 | Revue |

Aucune valeur de charge, durée de conservation ou délai de révocation n'est déclarée acquise. Les seuils doivent être fixés avec les opérateurs à partir des besoins et mesures du pilote. Les obligations applicables de protection des données et de cybersécurité doivent être validées avec les autorités compétentes.

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
