# Interopérabilité — Santé

> **Identifiant :** `togostack-ext-sante` · **Disponibilité :** `Partielle`

## Points d'échange et accès des formations sanitaires (`Catalogue v0.2`, `DA-02`)

- **Acteurs publics et privés** : les logiciels hospitaliers publics et privés se raccordent au [Médiateur d'échange](../../building-blocks/information-mediator/README.md) (`RSIA`) ; les acteurs privés passent obligatoirement par le **point d'accès des tiers** sur réseau dédié (`VPN` ou `SD-WAN`) avec authentification `TLS` mutuelle (`ARC-04`, `ARC-11`, `DA-02`), après habilitation par [Habilitation des tiers](../../building-blocks/third-party-accreditation/README.md).
- **Constat de l'existant (`A8`)** : l'échange au format `FHIR` n'est encore attesté pour aucun des systèmes recensés (`DHIS2`, dossier patient pilote, SIH de 5 hôpitaux).

Les conventions détaillées d'interopérabilité sectorielle restent **À venir**.

![Spécification détaillée en préparation](assets/coming-soon.svg)

[Retour à l'extension Santé](README.md)
