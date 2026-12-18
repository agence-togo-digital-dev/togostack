# Extension sectorielle : Santé

`togostack-ext-sante` · Standard d'échange arrêté : `FHIR` (`DA-01`)

La santé est proposée comme première extension sectorielle de la TOGOSTACK (`DA-21`). Chaque formation sanitaire reste libre de son logiciel de dossier médical, échange au format `FHIR` (*Fast Healthcare Interoperability Resources*) et verse une synthèse du patient dans un dépôt central de l'espace santé pour réutilisation par toute formation sanitaire habilitée.

| Domaine prioritaire | Rôle dans l'espace santé |
|---|---|
| [Dossier de santé partagé](../../use-cases/shared-health-record.md) | Synthèse minimale du patient consultable entre formations sanitaires publiques et privées |
| Identification des patients | Index des patients relié à l'`e-ID` (`DAT-16`) |
| Consentement et journal des accès | Accord du patient vérifié à chaque accès, gestion des accès d'urgence et journal consultable (`ESP-06`, `ESP-07`, `ESP-08`) |
| Agents IA en santé | Tout agent IA lisant des données de santé d'une personne est classé de risque élevé (`ESP-16`) |

## Sommaire de l'extension Santé

| Page | Objet | État |
|---|---|---|
| [Architecture sectorielle](sectoral-architecture.md) | Composants du dépôt central, usage direct et usage secondaire, systèmes en place | `Projet` |
| [Gouvernance des données](data-governance.md) | Écart limité au principe `P2` (`PRI-05`) et régimes d'accès | `Projet` |
| [Registres et référentiels](registries-and-referentials.md) | Index des patients, annuaires des professionnels et établissements, terminologies | `Projet` |
| [Modèle de données](data-model.md) | Format `FHIR` (`DA-01`), synthèse minimale du patient et question ouverte `DA-31` | `Projet` |
| [Interfaces de service](service-interfaces.md) | Contrats d'échange sectoriels OpenAPI et profils FHIR | `À venir` |
| [Interopérabilité](interoperability.md) | Raccordement des logiciels hospitaliers publics et privés au médiateur d'échange | `Projet` |
| [Sécurité et confidentialité](security-and-privacy.md) | Consentement, TLS mutuel, environnement sécurisé et règle sur les agents IA (`ESP-16`) | `Projet` |
| [Briques mobilisées](mobilized-building-blocks.md) | Correspondance entre composants de l'espace santé et briques du socle | `Projet` |
| [Cas d'usage](use-cases.md) | Parcours de dossier de santé partagé | `Projet` |
| [Exigences spécifiques](specific-requirements.md) | Exigences sectorielles complémentaires de la santé | `À venir` |
| [Tests et conformité](testing-and-compliance.md) | Certification des logiciels de dossier patient et homologation des acteurs | `À venir` |
