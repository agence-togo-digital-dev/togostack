# Rapport de migration — Restructuration TOGOSTACK Specifications pour GitBook

> **Branche locale :** `feature/togostack-specs-restructuring` · **Portée :** préparation locale à relire (aucun push, merge, tag ou changement distant effectué)

## 1. État initial et état final

### État initial détecté
- **Dépôt** : `agence-togo-digital-dev/togostack`, issu d'un clone initial de `GovStackWorkingGroup/specifications` (commits `06bf0d0`, `5cde7b8`, `7766d15` sur `main`).
- **Contenus suivis avant migration** : `README.md`, `SUMMARY.md`, `contributing.md`, `LICENSE.txt`, `.gitbook.yaml` (`root: ./`), `gitbook-docs.yaml`, `.gitbook/assets/` (`CL1.png`–`CL8.png`, `introduction-togostack.jpg`), `technical-specifications/building-blocks.md`, `digital-sovereignty-cloud-infrastructure/` (5 fichiers), `release-notes/` (`README.md`, `23q4.md` intitulé `# 26Q1`), `building-blocks/messaging/` (`README.md`, `project-overview.md` avec remplacement partiel GovStack → TogoStack, 5 PNG), et `togostack-ui-ux-guidelines/` (exclu).
- **Sources de travail locales** : `_sources/togostack/` (14 documents `.docx`, 2 archives dans `archives/`, 2 fichiers de contexte dans `contexte/`).

### État final produit
- **Racine publiée dédiée (`docs/`)** :
  - `docs/README.md` (`TOGOSTACK Specifications`) et `docs/SUMMARY.md` (8 groupes).
  - **8 rubriques** : `overview/` (10 pages), `architecture/` (9 pages), `building-blocks/` (accueil catalogue + 23 répertoires de briques × (`README.md` + 13 chapitres) = 322 fichiers), `ai-native/` (6 pages), `service-patterns/` (5 pages), `use-cases/` (8 pages), `sectoral-implementations/` (5 pages transversales + `health/` 12 pages + `agriculture/` 12 pages au même niveau), `compliance/` (10 pages).
  - Ressources partagées : `coming-soon.svg` (source unique `_templates/assets/coming-soon.svg`, 11 copies identiques), 4 schémas PNG extraits des `.docx` (`a3-lifecycle.png`, `b1-reference-architecture.png`, `mediator-logical-architecture.png`, `mediator-exchange-sequence.png`) et `introduction-togostack.jpg`.
- **Hors publication** : `_reference/govstack/`, `_templates/`, `scripts/`, `reports/`, `LICENSE.txt`, `README.md` (dépôt).
- **Exclus du suivi Git via `.gitignore`** : `_sources/`, `PROMPT_TOGOSTACK_GitBook.md`.
- **Dossier exclu maintenu intact** : `togostack-ui-ux-guidelines/` n'a été ni parcouru, ni lu, ni déplacé, ni modifié, ni supprimé ; toute référence de navigation ou de publication pointant vers ce dossier a été retirée.

## 2. Inventaire des déplacements (`git mv`) et éléments conservés

| Ancien chemin suivi | Nouveau chemin (`git mv` / copie) | Statut / Usage |
|---|---|---|
| `technical-specifications/building-blocks.md` | `_reference/govstack/technical-specifications/building-blocks.md` | Archivé hors publication (correspondance dans `building-blocks/README.md`) |
| `digital-sovereignty-cloud-infrastructure/*` | `_reference/govstack/digital-sovereignty-cloud-infrastructure/*` | Archivé hors publication (référencé dans `architecture/govstack-references.md`) |
| `.gitbook/assets/CL1.png`–`CL8.png` | `_reference/govstack/.gitbook/assets/CL1.png`–`CL8.png` | Archivé hors publication avec `architectural-graphics.md` |
| `.gitbook/assets/introduction-togostack.jpg` | `docs/assets/introduction-togostack.jpg` | Publié sur `docs/README.md` |
| `building-blocks/messaging/*` | `_reference/govstack/building-blocks/messaging/*` | Archivé hors publication (la brique nationale reste « À venir ») |
| `release-notes/*` | `_reference/govstack/release-notes/*` | Archivé hors publication (non transposé dans `overview/version-history.md`) |
| `contributing.md` | `_reference/govstack/contributing.md` | Archivé hors publication (remplacé par `docs/overview/contributing.md` issu d'A4) |
| `SUMMARY.md` | `_reference/govstack/SUMMARY.md` | Archivé hors publication (remplacé par `docs/SUMMARY.md`) |
| `README.md` (copie archive) | `_reference/govstack/README.md` | Copie archivée ; `README.md` racine adapté au dépôt |
| `LICENSE.txt` | `LICENSE.txt` | Conservé intact à la racine |

## 3. Correspondances GovStack traitées

| Brique / Volet GovStack | Traitement TOGOSTACK | État national |
|---|---|---|
| `Identity` | `togostack-bb-identite` (`docs/building-blocks/identity/`) — authentification et fédération (`e-ID` pour identité fondamentale) | `Documentée` (`v0.1` / `Projet`) |
| `Information Mediator` | `togostack-bb-mediateur` (`docs/building-blocks/information-mediator/`) — alignement `1.1.1` et extensions nationales | `Documentée` (`v0.1.0` / `Projet`) |
| `Consent` | `togostack-bb-consentement` | `À venir` (lien externe vérifié) |
| `Digital Registries` | `togostack-bb-referentiels` | `À venir` (lien externe vérifié) |
| `E-Signature` | `togostack-bb-signature` | `À venir` (lien externe vérifié) |
| `GIS` | `togostack-bb-sig` | `À venir` (lien externe vérifié) |
| `Messaging` | `togostack-bb-messagerie` (reprise brute amont archivée dans `_reference/govstack/building-blocks/messaging/`) | `À venir` (lien externe vérifié) |
| `Payments` | `togostack-bb-paiement` | `À venir` (lien externe vérifié) |
| `Wallet` | `togostack-bb-portefeuille` | `À venir` (lien externe vérifié) |
| `Registration`, `Workflow`, `Scheduler` | `togostack-bb-guichet` (`Scheduler` rattaché comme fonction) | `À venir` (lien externe vérifié) |
| `Cloud Infrastructure` | Profils de déploiement `B7` et distribution `G2` ; analyse SCS archivée | `Partielle` |
| `E-Marketplace` | Écartée (`DA-20` proposée) | Sans objet |

## 4. Conflits, écarts et manques relevés (non arbitrés silencieusement)

1. **Périmètre des briques : 21 vs 23 briques** : le texte de `Catalogue_des_livrables_v0.2.docx` (§ En bref, § Famille C) et la fiche `DA-19` annoncent « 21 briques » (fusion lac + décisionnel ; retrait de `backend` vers `G9`), alors que le tableau du Catalogue `v0.2` liste 23 lignes (`togostack-bb-backend`, `togostack-bb-donnees` et `togostack-bb-decisionnel` séparées). Les 23 dossiers demandés ont été créés et l'écart est signalé dans `docs/building-blocks/README.md` et `docs/architecture/reference-architecture.md`.
2. **Comptage des exigences transversales B5 : 56 vs 66** : le tableau de présentation de `B4_B5_B6_Cadre_exigences_transversales_et_contrat_IA_v0.1.docx` et `Presentation_TOGOSTACK_v0.1.docx` mentionnent « 56 exigences communes », alors que les cinq tableaux de la Partie 2 comportent **66 exigences** (`13 ARC + 15 SEC + 16 DAT + 14 QUA + 8 DEP`). Les 66 exigences ont toutes été préservées et l'écart est consigné dans `docs/architecture/cross-cutting-requirements.md`.
3. **Plan à 10 chapitres de `C_Mediateur_echange_v0.1.0.docx` vs gabarit B4 à 13 chapitres** : les 10 chapitres sources ont été répartis sur les 13 chapitres B4 sans perte ni invention ; la correspondance figure dans `docs/building-blocks/information-mediator/README.md`.
4. **Principe `P6` inconnu dans `B2`** : le texte source indique que le `P6` d'origine n'a pas été retrouvé et propose la traçabilité comme hypothèse de travail ; cette réserve est conservée intégralement dans `docs/overview/guiding-principles.md`.
5. **Notations de version** : écarts entre notations abrégées (`v0.1`, `v0.2`, `v0.3`, `0.1`) et format A3 à trois chiffres (`0.1.0`), ainsi que le Catalogue `v0.2` qualifié de « proposition » tout en portant un numéro de version (contrairement à A3). Conservés tels quels et signalés dans `docs/overview/version-history.md`.
6. **Livrables absents des sources (`À venir`)** : `A9`, `B3`, `B7`–`B13` détaillés, `D1`–`D7` détaillés, `E1`–`E9`, `F1`–`F11` détaillés, `G1`–`G9`, `H1`–`H9`, `I1`–`I6`, `J1`–`J3` détaillés (dont `Santé` partielle et `Agriculture` à venir), et 21 spécifications de briques.
7. **Éléments visuels `.docx` vérifiés** : les 16 fichiers `.docx` ont été extraits localement ; les pages de couverture (`image1.png`) ont été ignorées et les 4 schémas techniques utiles (`A3`, `B1`, 2 schémas `Médiateur`) ont été extraits et publiés. Aucun PDF ni image non extractible dans `_sources/togostack/`. (`contexte/Plan_de_travail_2027_ATD.pptx` et `contexte/Note_de_contexte.txt` n'ont pas été publiés et aucune exigence n'en a été déduite.)

## 5. Changements de configuration et limites des contrôles

- **Configuration** : `.gitbook.yaml` pointe désormais vers `root: ./docs/` avec redirections de l'ancien contenu migré ; `gitbook-docs.yaml` déclare les 8 sections et 8 espaces sous `./docs/` (retrait complet de `togostack-ui-ux-guidelines/`). Une configuration par espace (`SUMMARY.md` + `.gitbook.yaml`) est fournie dans chacune des 8 rubriques.
- **Limites des contrôles** : `scripts/validate-docs.py` valide localement la structure, les identifiants, les exigences extraites, les liens relatifs, les ancres, la casse, le SVG, les blocs Mermaid, l'absence de fuites et les orphelins. **Aucun rendu distant GitBook**, **aucun test de domaine (`https://specs.togostack.gouv.tg`)** et **aucune vérification de liens externes HTTP** n'ont été exécutés hors ligne.
