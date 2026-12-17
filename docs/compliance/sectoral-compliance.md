# Conformité des extensions sectorielles

> **Livrables :** `F10` (Certification des acteurs tiers et de leurs logiciels), `H9` (Convention type d'accès), Famille `J` · **Disponibilité :** `Partielle`

## En bref

Une extension sectorielle hérite de tout le socle et passe par la validation du comité d'architecture puis un avis conforme du régulateur avant publication (`A2`, `A3 § 6.2`, `PRO-25`). Les acteurs privés et leurs logiciels accédant à un espace sectoriel doivent être certifiés (`F10`) et admis par [Habilitation des tiers](../building-blocks/third-party-accreditation/README.md).

## Règles attestées pour l'extension Santé (`DA-01`, `Catalogue v0.2`)

- **Certification des logiciels hospitaliers** : tout logiciel de dossier médical raccordé à l'espace santé doit prouver sa conformité au format d'échange unique `FHIR` (`DA-01`), dans la version et les profils qui seront fixés en `DA-31`.
- **Accès réseau et certificats (`DA-02`, `ARC-11`, `SEC-04`)** : réseau dédié en VPN ou SD-WAN avec authentification TLS mutuelle ; autorité de délivrance et de révocation des certificats des tiers à désigner (`DA-23`).

La procédure complète `F10` et la convention type `H9` restent **À venir**.

![Procédure détaillée F10 à venir](assets/coming-soon.svg)
