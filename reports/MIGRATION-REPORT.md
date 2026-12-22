# Rapport de migration : TOGOSTACK Specifications V1 (`2026-12-22`)

> **Branche locale :** `feature/togostack-specs-restructuring` · **Portée :** réactivation des rubriques `01`, `02` et `04` avec les `13` briques validées (`03`) et passage de l'ensemble actif en version `1.0` / `1.0.0` (`Validée` / `Publiée`)

## 1. État des rubriques et versions actives

- **Rubriques actives (version V1 : `1.0.0` / `1.0`, état `Publiée` / `Validée`)** :
  - `01. Vue d'ensemble` (`overview/`, 10 pages) : décommentée dans `docs/SUMMARY.md` et `gitbook-docs.yaml`.
  - `02. Architecture` (`architecture/`, 9 pages) : décommentée dans `docs/SUMMARY.md` et `gitbook-docs.yaml`.
  - `03. Briques` (`building-blocks/`) : [Catalogue des briques](file:///d:/ATD/Templates/TogoStack/TogoStack/docs/building-blocks/README.md), [Socle commun](file:///d:/ATD/Templates/TogoStack/TogoStack/docs/building-blocks/common-foundation.md), [Modèle de fiche](file:///d:/ATD/Templates/TogoStack/TogoStack/docs/building-blocks/sheet-template.md) et les **13 briques validées** (`IDN`, `ECH`, `SIG`, `REG`, `DEM`, `PAI`, `NOT`, `ARC`, `CAT`, `LAC`, `DEC`, `ESP`, `CAG`), chacune en version `1.0` validée.
  - `04. Natif IA` (`ai-native/`, 6 pages) : décommentée dans `docs/SUMMARY.md` et `gitbook-docs.yaml`.
- **Éléments maintenus en commentaire (`<!-- ... -->` / `#`)** :
  - Les 11 autres briques non validées (`authorization`, `consent`, `third-party-accreditation`, `wallet`, `digital-workplace`, `business-backend`, `gis`, `knowledge-base`, `ai-gateway`, `agent-registry`, `ai-observability`).
  - Les rubriques `05. Patrons de services`, `06. Cas d'usage`, `07. Implémentations sectorielles` et `08. Conformité`.
- **Exclusions maintenues** : `togostack-ui-ux-guidelines/` intact ; `_sources/`, `PROMPT_TOGOSTACK_GitBook.md`, `Directive.md`, `TOGOSTACK_export_*.zip` et `TOGOSTACK-*.zip` ignorés par `.gitignore`.

## 2. Rappel des pièces manquantes (`schemas/` et `openapi/`)

Les 41 liens vers des schémas JSON et fichiers OpenAPI absents du zip dans `identity`, `information-mediator`, `digital-registries`, `registration-and-workflow` et `messaging` restent neutralisés en texte code (`*(à joindre)*`).
