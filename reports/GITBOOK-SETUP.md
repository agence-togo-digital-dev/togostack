# Configuration GitBook et procédure d'exploitation (`GITBOOK-SETUP.md`)

> **État :** Configuration locale prête pour revue (aucune modification distante effectuée)

## 1. Configuration active dans le dépôt

1. **Mode mono-espace (`.gitbook.yaml` à la racine)** :
   - `root: ./docs/` isole la racine publiée hors de `_sources/`, `_reference/`, `_templates/`, `scripts/`, `reports/`, `PROMPT_TOGOSTACK_GitBook.md`, `Directive.md` et `togostack-ui-ux-guidelines/`.
   - `structure.readme: README.md` (`docs/README.md`) et `structure.summary: SUMMARY.md` (`docs/SUMMARY.md`, 8 groupes dont `04. Natif IA`).
2. **Mode multi-espaces (`gitbook-docs.yaml` à la racine + configuration par espace)** :
   - Titre du site : `TOGOSTACK Specifications`.
   - 8 `section` (`section-overview` par défaut, `section-architecture`, `section-building-blocks`, `section-ai-native` intitulée `Natif IA`, `section-service-patterns`, `section-use-cases`, `section-sectoral-implementations`, `section-compliance`), chacune pointant vers `./docs/<rubrique>` (`language: fr`) avec son `.gitbook.yaml` et son `SUMMARY.md` propres.

## 2. Déconnexion de `togostack-ui-ux-guidelines/` et exclusions Git

- Le dossier `togostack-ui-ux-guidelines/` demeure intact et exclu de `.gitbook.yaml` et `gitbook-docs.yaml` (tout espace GitBook distant lié doit être détaché manuellement dans l'interface GitBook).
- `.gitignore` exclut `_sources/`, `PROMPT_TOGOSTACK_GitBook.md` et `Directive.md`.

## 3. Flux de publication recommandé

- **Branche locale de préparation :** `feature/togostack-specs-restructuring`.
- **Source unique Markdown :** dépôt de référence (`PRO-01`, `DA-16`) avec revue des demandes de modification (`PRO-27`) et publication opposable depuis les étiquettes de version autorisées après signature de l'acte de publication (`PRO-28` à `PRO-30`).
- **Visuels vérifiés localement :** schémas PNG (`a3-lifecycle.png`, `b1-reference-architecture.png`, `b3-interoperability-flow.png`, schémas Médiateur) présents à la fois dans `docs/assets/` et dans les répertoires `assets/` de chaque espace concerné ; aucune illustration `coming-soon.svg` dans `docs/`.
