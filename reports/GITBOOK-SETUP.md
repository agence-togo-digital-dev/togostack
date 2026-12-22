# Configuration GitBook et procédure d'exploitation (`GITBOOK-SETUP.md`)

> **État :** Configuration locale prête pour revue (aucune modification distante effectuée)

## 1. Configuration active dans le dépôt

1. **Mode mono-espace (`.gitbook.yaml` à la racine)** :
   - `root: ./docs/` avec `docs/README.md` et `docs/SUMMARY.md`.
   - `docs/SUMMARY.md` expose uniquement `Catalogue des briques`, `Socle commun`, `Modèle de fiche` et les 13 briques validées (12 chapitres chacune) ; les 11 briques non validées et les rubriques `01`, `02`, `04`–`08` sont commentées (`<!-- ... -->`).
2. **Mode multi-espaces (`gitbook-docs.yaml`)** :
   - Seule la section `section-building-blocks` (`./docs/building-blocks`, `default: true`) est active ; les 7 autres sections sont commentées.

## 2. Exclusions Git maintenues

- `togostack-ui-ux-guidelines/` intact et exclu.
- `.gitignore` exclut `_sources/`, `PROMPT_TOGOSTACK_GitBook.md`, `Directive.md`, `TOGOSTACK_export_*.zip` et `TOGOSTACK-*.zip`.
