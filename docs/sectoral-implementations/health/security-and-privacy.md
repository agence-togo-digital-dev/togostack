# Sécurité et confidentialité — Santé

> **Identifiant :** `togostack-ext-sante` · **Disponibilité :** `Partielle`

## Garanties prévues par le socle et le Catalogue (`v0.2`)

- **Hébergement et sensibilité (`DAT-12`, `SEC-06`)** : données personnelles et sensibles chiffrées au repos et hébergées au Togo, sous réserve de la loi n° 2019-014 (`DAT-08`, `DAT-13`) et de l'avis de l'IPDCP et de l'ANCy.
- **Consentement et journal des accès** : vérification préalable de l'accord du patient ([Consentement](../../building-blocks/consent/README.md)), gestion tracée des accès d'urgence, et journalisation immuable de qui a vu quoi avec quel droit ([Archivage électronique](../../building-blocks/electronic-archiving/README.md), `SEC-08`, `SEC-13`).
- **Accès des tiers et certificats (`DA-02`, `DA-23`)** : authentification mutuelle TLS et certificat client révocable ; l'autorité délivrant les certificats des acteurs privés reste à désigner (`DA-23`).
- **Séparation soin / analyse** : les données d'analyse pseudonymisées restent confinées dans l'espace sans extraction.

Les exigences de sécurité propres au secteur Santé restent **À venir**.

![Spécification détaillée en préparation](assets/coming-soon.svg)

[Retour à l'extension Santé](README.md)
