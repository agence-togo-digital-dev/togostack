# Rapport de migration : Briques validées TOGOSTACK (`2026-12-22`)

> **Branche locale :** `feature/togostack-specs-restructuring` · **Portée :** intégration des 13 briques validées issues de `TOGOSTACK-20261222T105013Z-1-001.zip` et mise en commentaire du reste dans la navigation

## 1. État du corpus intégré

- **Documents transversaux des briques publiés** :
  - [Catalogue des briques](file:///d:/ATD/Templates/TogoStack/TogoStack/docs/building-blocks/README.md) (`v0.1`)
  - [Socle commun](file:///d:/ATD/Templates/TogoStack/TogoStack/docs/building-blocks/common-foundation.md) (`v0.2`, exigences `SOC-SEC`, `SOC-AUT`, `SOC-DON`, `SOC-JRN`, `SOC-DSP`, `SOC-INC`, `SOC-STD`, `SOC-NOM`, `SOC-IA`, `SOC-CTR`)
  - [Règles de rédaction et modèle de fiche](file:///d:/ATD/Templates/TogoStack/TogoStack/docs/building-blocks/sheet-template.md) (`v0.1`, plan en 12 chapitres)
- **13 briques validées mises à jour (chacune en `README.md` + 12 chapitres)** :
  - `IDN` — Identité (`v0.5`) → `docs/building-blocks/identity/`
  - `ECH` — Échange de données (`v0.2` en en-tête / fichier `v0.1`) → `docs/building-blocks/information-mediator/`
  - `SIG` — Signature électronique (`v0.1`) → `docs/building-blocks/electronic-signature/`
  - `REG` — Registres et référentiels (`v0.2`) → `docs/building-blocks/digital-registries/`
  - `DEM` — Démarches et workflow (`v0.2`) → `docs/building-blocks/registration-and-workflow/`
  - `PAI` — Paiement (`v0.1`) → `docs/building-blocks/payments/`
  - `NOT` — Notification et messagerie (`v0.2`) → `docs/building-blocks/messaging/`
  - `ARC` — Archivage (`v0.1`) → `docs/building-blocks/electronic-archiving/`
  - `CAT` — Catalogue et gouvernance des données (`v0.1`) → `docs/building-blocks/data-catalog/`
  - `LAC` — Lac et produits de données (`v0.1`) → `docs/building-blocks/data-platform/`
  - `DEC` — Décisionnel et tableaux de bord (`v0.1`) → `docs/building-blocks/business-intelligence/`
  - `ESP` — Espaces sécurisés sectoriels (`v0.1`) → `docs/building-blocks/sectoral-spaces/`
  - `CAG` — Concepteur d'agents et de MCP (`v0.1`) → `docs/building-blocks/agent-builder/`
- **Navigation commentée (`<!-- ... -->`)** : les 11 autres briques et les 7 autres rubriques (`01`, `02`, `04`–`08`) sont commentées dans `docs/SUMMARY.md`, `docs/building-blocks/SUMMARY.md` et `gitbook-docs.yaml` sans supprimer leurs fichiers sur disque.
- **Exclusions maintenues** : `togostack-ui-ux-guidelines/` intact ; `_sources/`, `PROMPT_TOGOSTACK_GitBook.md`, `Directive.md`, `TOGOSTACK_export_*.zip` et `TOGOSTACK-*.zip` ignorés dans `.gitignore`.

## 2. Pièces référencées mais absentes de l'archive (`schemas/` et `openapi/`)

Les 41 liens vers des schémas JSON et fichiers OpenAPI mentionnés dans les 5 fiches suivantes n'étaient pas inclus dans `TOGOSTACK-20261222T105013Z-1-001.zip` et ont été neutralisés en texte code (`*(à joindre)*`) pour éviter tout lien cassé :
- `identity` (`v0.5`) : `schemas/correspondance-demande.schema.json`, `schemas/correspondance-reponse.schema.json`, `schemas/jeton-agent.schema.json`, `openapi/identite.openapi.yaml` (note : les 6 schémas `v0.3` existants sont conservés dans `identity/schemas/`).
- `information-mediator` (`ECH`) : 5 schémas JSON et `openapi/echange.openapi.yaml`.
- `digital-registries` (`REG`) : 10 schémas JSON et `openapi/registres.openapi.yaml`.
- `registration-and-workflow` (`DEM`) : 10 schémas JSON et `openapi/demarches.openapi.yaml`.
- `messaging` (`NOT`) : 7 schémas JSON et `openapi/notification.openapi.yaml`.
