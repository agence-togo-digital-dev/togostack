# Extension sectorielle — Santé

> **Identifiant proposé :** `togostack-ext-sante` · **Livrable :** `J2` du catalogue (`v0.2`) · **Décisions A7 :** `DA-01` (FHIR arrêté), `DA-21` (1er secteur), `DA-31` (version FHIR ouverte) · **État A3 :** `Non renseigné` · **Disponibilité :** `Partielle`

> **Plan de travail à valider :** cette rubrique rassemble les orientations déjà consignées dans le Catalogue des livrables (`v0.2`), l'État des lieux (`A8`) et les Principes directeurs (`B2`). Les chapitres sans source nationale restent marqués « À venir ».

## Périmètre et schéma retenu

La santé est la **première extension sectorielle** de la TOGOSTACK (`DA-21`). Le schéma retenu laisse chaque formation sanitaire libre de son logiciel de dossier médical, impose **`FHIR`** comme format d'échange unique (`DA-01`) et verse les informations de synthèse du patient dans un dépôt central de l'espace santé pour réutilisation par toute autre formation sanitaire habilitée.

Sujets prioritaires du périmètre :
- **Dossier de santé partagé** (lié au cas d'usage [Dossier de santé partagé](../../use-cases/shared-health-record.md), `togostack-uc-dossier-sante`).
- **Identification des patients** via l'`e-ID` (index des patients relié à l'`e-ID`, `DAT-16`).
- **Gestion du consentement** et journalisation des accès (`togostack-bb-consentement`, `togostack-bb-archivage`).

## Sommaire de l'extension Santé

| Page | Sujet | Disponibilité |
|---|---|---|
| [Architecture sectorielle](sectoral-architecture.md) | Composants du dépôt central, soins et analyse | `Partielle` |
| [Gouvernance des données](data-governance.md) | Responsabilité d'auteur et régimes d'accès | `Partielle` |
| [Registres et référentiels](registries-and-referentials.md) | Index des patients, annuaires, terminologies | `Partielle` |
| [Modèle de données](data-model.md) | Standard `FHIR` (`DA-01`), synthèse minimale, `DA-31` ouverte | `Partielle` |
| [Interfaces de service](service-interfaces.md) | Contrats d'échange sectoriels | `À venir` |
| [Interopérabilité](interoperability.md) | Point d'accès des tiers, `RSIA`, logiciels hospitaliers | `Partielle` |
| [Sécurité et confidentialité](security-and-privacy.md) | Consentement, TLS mutuel, séparation soin/analyse | `Partielle` |
| [Briques mobilisées](mobilized-building-blocks.md) | Correspondance composants / briques du socle | `Documentée` (orientations) |
| [Cas d'usage](use-cases.md) | Lien avec `D7 — Dossier de santé partagé` | `Partielle` |
| [Exigences spécifiques](specific-requirements.md) | Exigences sectorielles complémentaires | `À venir` |
| [Tests et conformité](testing-and-compliance.md) | Certification des logiciels hospitaliers (`F10`) | `À venir` |
