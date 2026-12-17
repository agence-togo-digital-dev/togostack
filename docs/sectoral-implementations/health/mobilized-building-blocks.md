# Briques mobilisées — Santé

> **Identifiant :** `togostack-ext-sante` · **Source :** Catalogue des livrables `v0.2` · **Disponibilité :** `Documentée` (cartographie préliminaire)

## Correspondance composants Santé et briques du socle

| Composant de l'espace Santé | Rôle | Brique du socle mobilisée |
|---|---|---|
| Index des patients | Identifiant unique par patient, relié à l'`e-ID` | [Identité et délégation](../../building-blocks/identity/README.md), [Registres et référentiels](../../building-blocks/digital-registries/README.md) |
| Annuaires des professionnels et des établissements | Savoir qui écrit et qui lit | [Registres et référentiels](../../building-blocks/digital-registries/README.md) |
| Terminologies | Codes communs des diagnostics, actes et médicaments | [Registres et référentiels](../../building-blocks/digital-registries/README.md) |
| Dépôt central du dossier | Informations du patient réutilisables partout | Aucune (composant propre à l'extension) |
| Point d'accès des logiciels hospitaliers | Entrée et sortie des échanges ; réseau dédié VPN/SD-WAN et TLS mutuel pour les tiers | [Médiateur d'échange](../../building-blocks/information-mediator/README.md), [Habilitation des tiers](../../building-blocks/third-party-accreditation/README.md) |
| Accord du patient et journal des accès | Qui a vu quoi, avec quel droit | [Consentement](../../building-blocks/consent/README.md), [Archivage électronique](../../building-blocks/electronic-archiving/README.md) |
| Analyse épidémiologique et pilotage (`DHIS2` selon `A8`) | Entrepôt de données pseudonymisées pour l'analyse | [Lac et produits de données](../../building-blocks/data-platform/README.md) |
| Certification des logiciels | Preuve qu'un logiciel respecte le format `FHIR` | Suite de tests et catalogue ([Conformité](../../compliance/README.md)) |

[Retour à l'extension Santé](README.md)
