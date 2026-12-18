# Interopérabilité : Santé

Les formations sanitaires publiques et les acteurs privés se raccordent au médiateur d'échange selon leurs voies d'accès respectives.

| Volet | Règle d'interopérabilité |
|---|---|
| Raccordement au médiateur et point d'accès des tiers | Les établissements publics échangent via le [Médiateur d'échange](../../building-blocks/information-mediator/README.md) ; les cliniques, laboratoires, pharmacies et éditeurs privés passent par le point d'accès des tiers sur réseau dédié (`VPN` ou `SD-WAN`) avec authentification `TLS` mutuelle après habilitation (`DA-02`, `ESP-10`). |
| État des systèmes recensés | L'échange au format `FHIR` n'est établi pour aucun des systèmes recensés à ce jour (`DHIS2`, dossier patient en pilote, système d'information hospitalier de cinq hôpitaux) ; chaque logiciel raccordé devra réussir les tests de conformité FHIR (`ESP-12`). |

[Retour à l'extension Santé](README.md)
