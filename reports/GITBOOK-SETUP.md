# Configuration GitBook et procédure d'exploitation (`GITBOOK-SETUP.md`)

> **État :** Version V1 prête (`01`, `02`, `03` Briques validées, `04`)

## 1. Configuration active dans le dépôt

1. **Mode mono-espace (`.gitbook.yaml` à la racine)** :
   - `root: ./docs/` avec `docs/README.md` et `docs/SUMMARY.md`.
   - `docs/SUMMARY.md` expose les rubriques `01. Vue d'ensemble`, `02. Architecture`, `03. Briques` (13 briques validées, Catalogue, Socle commun, Modèle de fiche) et `04. Natif IA`. Les 11 briques non validées et les rubriques `05` à `08` restent commentées (`<!-- ... -->`).
2. **Mode multi-espaces (`gitbook-docs.yaml`)** :
   - Sections actives : `section-overview` (`default: true`), `section-architecture`, `section-building-blocks` et `section-ai-native`.
   - Sections commentées : `section-service-patterns`, `section-use-cases`, `section-sectoral-implementations` et `section-compliance`.
