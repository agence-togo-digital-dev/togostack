# Configuration GitBook et procédure d'exploitation (`GITBOOK-SETUP.md`)

> **Statut :** Configuration locale prête pour revue · **Aucune modification distante effectuée**

## 1. Configuration réellement détectée avant migration

- **Dépôt GitHub :** `agence-togo-digital-dev/togostack` (branche par défaut : `main`).
- **Fichiers détectés avant migration :**
  - `.gitbook.yaml` : `root: ./`, `readme: README.md`, `summary: SUMMARY.md`.
  - `gitbook-docs.yaml` (commit `5cde7b8`) : déclarait `title: TogoStack` et 5 sections (`section-technical-specifications`, `section-digital-sovereignty-cloud-infrastructure`, `section-building-blocks`, `section-togostack-ui-ux-guidelines`, `section-release-notes`).
  - `SUMMARY.md` racine : sommaire hérité du clone GovStack avec liens externes vers `specs.govstack.global` et liens locaux vers `togostack-ui-ux-guidelines/`.
- **Identifiants distants GitBook :** aucun identifiant d'organisation, de site ou d'espace distant GitBook n'est stocké dans le dépôt (ne pas en inventer).

## 2. Organisation retenue après migration

Le dépôt supporte deux modes sans duplication de contenu :

1. **Mode mono-espace (`.gitbook.yaml` à la racine)** :
   - `root: ./docs/` — isole physiquement la racine publiée hors de `_sources/`, `_reference/`, `_templates/`, `scripts/`, `reports/`, `PROMPT_TOGOSTACK_GitBook.md` et `togostack-ui-ux-guidelines/`.
   - `structure.readme: README.md` (`docs/README.md`) et `structure.summary: SUMMARY.md` (`docs/SUMMARY.md` structuré en **8 groupes**).
   - `redirects:` préserve les anciennes URL suivies (sans aucune redirection vers `togostack-ui-ux-guidelines/`).
   - *Rappel GitBook :* le seul fichier `SUMMARY.md` ne crée pas d'onglets de navigation de haut niveau dans un site GitBook ; les onglets / sections proviennent de la configuration multi-espaces ou de l'interface GitBook Site.

2. **Mode multi-espaces (`gitbook-docs.yaml` à la racine + configuration par espace)** :
   - Titre du site : `TOGOSTACK Specifications` (domaine cible proposé : `https://specs.togostack.gouv.tg` — non encore en service).
   - 8 `section` (une par rubrique, `section-overview` marquée `default: true`), chacune contenant un espace pointant vers `./docs/<rubrique>` (`language: fr`), accompagné d'un `.gitbook.yaml` et d'un `SUMMARY.md` propres dans chaque répertoire.
   - La clé `section-building-blocks` est conservée ; `section-togostack-ui-ux-guidelines` et ses espaces ont été retirés de `gitbook-docs.yaml`.

## 3. Déconnexion à prévoir pour `togostack-ui-ux-guidelines/`

Si un espace GitBook distant dans l'organisation togolaise est déjà synchronisé avec le dossier `togostack-ui-ux-guidelines/` (issu de l'ancien `gitbook-docs.yaml` ou d'une configuration manuelle dans l'interface GitBook) :
1. **Ne pas supprimer brutalement de fichiers dans Git** (le dossier a été laissé intact comme exigé).
2. Dans l'interface **GitBook Site / Organization**, **détacher ou déconnecter** manuellement l'espace associé à `togostack-ui-ux-guidelines/` du site publié `TOGOSTACK Specifications`, puis vérifier qu'il n'apparaît plus dans la navigation publiée.

## 4. Choix de la branche, sens de synchronisation et chaîne officielle (`PRO-27` à `PRO-30`)

- **Branche de préparation :** `feature/togostack-specs-restructuring` (revue locale avant toute intégration sur `main`).
- **Sens de synchronisation recommandé :** **GitHub → GitBook** (source unique en Markdown dans le dépôt `G1`, conformément à `PRO-01` et `DA-16`). Toute modification éditoriale doit passer par une demande de modification relue (`PRO-27`).
- **Séparation prévisualisation / canal officiel (`PRO-28` à `PRO-30`) :**
  - *Prévisualisation éditoriale :* peut suivre la branche de travail `main` (ou une branche de prévisualisation) sur un site de revue interne non opposable.
  - *Portail officiel opposable :* doit être généré exclusivement de manière reproductible à partir des **étiquettes Git autorisées** (`<identifiant>-<version>`, ex. `togostack-bb-identite-1.0.0`) posées par le secrétariat après signature de l'acte de publication (`H2`), avec accès permanent aux archives, y compris aux versions retirées (`PRO-30`).
  - *Important :* cette chaîne automatisée d'étiquetage et de publication depuis tags n'est pas encore déployée ni vérifiée techniquement.

## 5. Vérifications manuelles restantes avant activation en production

1. Connecter le dépôt `agence-togo-digital-dev/togostack` à l'organisation GitBook de l'ATD et choisir le mode actif (mono-espace via `.gitbook.yaml` ou site multi-espaces via `gitbook-docs.yaml`).
2. Déconnecter tout espace distant éventuellement lié à `togostack-ui-ux-guidelines/`.
3. Configurer le domaine personnalisé proposé (`https://specs.togostack.gouv.tg`, TLS et DNS) lorsqu'il sera mis en service.
4. Contrôler le rendu visuel des tableaux, des blocs Mermaid et des images (`coming-soon.svg`, schémas PNG) dans l'aperçu GitBook (notamment en thème clair et sombre).
5. Vérifier le comportement des redirections `.gitbook.yaml` sur les anciennes URL.

## 6. Procédure de retour arrière

En cas d'anomalie après intégration :
1. Revenir à l'état antérieur de la branche cible avant fusion (`git revert` du commit de fusion, sans réécrire l'historique public).
2. Côté GitBook, resynchroniser depuis l'état antérieur ou basculer la source du site vers le commit précédent dans l'historique Git Sync.
3. En local sur la branche `feature/togostack-specs-restructuring`, les fichiers originaux GovStack restent intégralement conservés sous `_reference/govstack/`.
