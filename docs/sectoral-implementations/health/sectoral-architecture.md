# Architecture sectorielle — Santé

> **Identifiant :** `togostack-ext-sante` · **Disponibilité :** `Partielle`

## Principes d'architecture attestés (`Catalogue v0.2`)

- **Liberté du logiciel local, format commun imposé** : chaque formation sanitaire (publique ou privée) choisit librement son logiciel de dossier médical ; l'État certifie la conformité au format d'échange `FHIR` (`DA-01`).
- **Dépôt central du dossier** : composant propre à l'extension santé qui conserve la copie de référence partagée des informations du patient.
- **Séparation de deux usages** : le **soin** et l'**analyse** n'ont ni les mêmes droits d'accès ni les mêmes traces (`Catalogue v0.2`).
- **Existant recensé (`A8`)** : `DHIS2` (entrepôt statistique national pour l'analyse), dossier patient électronique en pilote, système d'information hospitalier de 5 hôpitaux (retenu en décembre 2024), `INAM` raccordée au `RSIA`.

Les spécifications techniques détaillées de l'architecture sectorielle et de sa variante embarquée (`J1 § 7`) restent **À venir**.

![Spécification détaillée en préparation](assets/coming-soon.svg)

[Retour à l'extension Santé](README.md)
