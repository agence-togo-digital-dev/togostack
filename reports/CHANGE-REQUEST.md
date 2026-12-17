# Projet de demande de modification (conforme à A4)

> **Statut :** Projet préparé pour revue — **aucun tag, acte de publication, validation ni version officielle créé.**

## 1. Demande de modification

| Rubrique | Contenu |
|---|---|
| **Référence** | `DM-togostack-global-0001` *(numéro proposé pour enregistrement par le secrétariat)* |
| **Titre** | Restructuration du dépôt de spécifications TOGOSTACK pour GitBook et intégration du corpus `v0.1`–`v0.3` |
| **Demandeur** | Équipe d'architecture / préparation éditoriale (pour instruction par la Gouvernance digitale de l'ATD) ; aucun intérêt commercial à déclarer |
| **Spécifications visées** | `togostack-vision` (`v0.3`), `togostack-presentation` (`v0.1`), `togostack-gouvernance` (`v0.1`), `togostack-processus` (`v0.1`), `togostack-contribuer` (`v0.1`), `togostack-glossaire` (`v0.1`), `togostack-decisions` (`v0.1`), `togostack-existant` (`v0.1`), `togostack-cadre` / `togostack-cfr` / `togostack-cfr-ia` (`v0.1`), `togostack-bb-identite` (`v0.1`), `togostack-bb-mediateur` (`v0.1.0`), `B1` (`v0.1`), `B2` (`v0.1`), `Catalogue des livrables` (`v0.2`) |
| **Éléments touchés** | Arborescence du dépôt, `.gitbook.yaml`, `gitbook-docs.yaml`, `docs/` (8 rubriques, 23 briques, 299 chapitres), `_reference/govstack/`, `_templates/`, `scripts/` |
| **Type de changement** | Restructuration éditoriale et préparation de publication (sans modification normative des exigences `v0.1`–`v0.3`, hormis le maintien des 23 briques au catalogue et la répartition en 13 chapitres du Médiateur) |
| **Motif** | Le dépôt initial contenait un clone partiel de GovStack (en anglais, avec liens `specs.govstack.global` et notes de version amont) ainsi que le dossier exclu `togostack-ui-ux-guidelines/` à la racine publiée, alors que les livrables nationaux TOGOSTACK se trouvaient uniquement en fichiers Word dans `_sources/togostack/`. |
| **Texte actuel / Texte proposé** | Avant : racine `./` héritée de GovStack sans rubriques nationales. Après : racine publiée isolée sous `docs/`, structurée en 8 rubriques françaises, 23 dossiers de briques au gabarit B4, originaux GovStack archivés dans `_reference/govstack/`, `togostack-ui-ux-guidelines/` exclu. |
| **Effet sur la version** | **Aucun changement de version normative** : tous les textes demeurent à leur version source exacte (`v0.1`, `v0.1.0`, `v0.2`, `v0.3`) et à l'état **`Projet`** (ou `Non renseigné` pour les pages `À venir`), en attente des revues prévues par `A3` et de l'inscription au cycle selon `A3 § 6.4`. |
| **Effet sur la conformité** | Prépare la traçabilité documentaire et les plans de tests (`Identité` `T-01`–`T-12`, `Médiateur` `T-01`–`T-18`) ; aucune exigence rendue opposable avant acte de publication (`H2`). |
| **Effet sur l'existant** | Aucun impact immédiat en production ; l'état des lieux `A8` est publié en vue de sa relecture par les détenteurs des 17 systèmes recensés. |
| **Liens et décisions associées** | `DA-01` à `DA-38` (`A7`), notamment `DA-15` (reprise GovStack), `DA-16` (source unique Markdown en `G1`), `DA-19` (périmètre 21 vs 23 briques), `DA-38` (Agriculture). |
| **Licence** | Reprise conforme aux licences existantes (`LICENSE.txt` Apache 2.0 pour le dépôt ; politique `H6` à arrêter). |

## 2. Changements normatifs ou éditoriaux distincts à arbitrer séparément

Les points suivants ont été **constatés et consignés sans être arbitrés silencieusement** ; chacun appelle une instruction distincte avant passage à l'état `Candidate` :

1. **Périmètre des briques (`21` vs `23`, `DA-19`)** : confirmer s'il faut conserver les 23 briques (avec `togostack-bb-backend`, `togostack-bb-donnees` et `togostack-bb-decisionnel` séparés) ou appliquer la fusion/reclassement proposée par `DA-19` et `B1`.
2. **Nombre d'exigences `togostack-cfr` (`56` annoncées vs `66` présentes dans B5)** : corriger le chiffre affiché dans le tableau de présentation de `B4/B5/B6` et `Presentation_TOGOSTACK`.
3. **Format du Médiateur d'échange (`10` sections sources vs `13` chapitres B4, `DA-15`)** : valider la répartition sur 13 chapitres et trancher entre adoption avec complément ou spécification dérivée vis-à-vis de GovStack `1.1.1`.
4. **Principe `P6` (`B2`)** : retrouver la formulation d'origine du cadre de référence du 20 novembre 2026 ou valider l'hypothèse proposée sur la traçabilité.
5. **Harmonisation des numéros de version (`v0.1` / `v0.2` / `v0.3` → `0.x.y` selon `A3`)** et statut du Catalogue `v0.2` (numéroté bien que qualifié de proposition).
6. **Déconnexion distante de `togostack-ui-ux-guidelines/`** dans l'organisation GitBook le cas échéant.

## 3. Registre des commentaires préparé (vierge — aucun avis inventé)

Conformément à `A3 § 3.2` (`PRO-09`), le tableau ci-dessous est préparé pour recueillir les commentaires de revue sans préjuger d'aucun avis :

| N° | Revue / Institution d'origine | Passage visé | Commentaire | Réponse du groupe / équipe | Suite donnée |
|---|---|---|---|---|---|
| *À renseigner lors des revues* | — | — | — | — | — |
