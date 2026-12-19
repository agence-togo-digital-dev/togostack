# Rapport de migration : TOGOSTACK Specifications pour GitBook (V2)

> **Branche locale :** `feature/togostack-specs-restructuring` · **Portée :** mise à jour complète depuis `_sources/togostack/V2/` et `Directive.md` (aucun push, merge, tag ou changement distant effectué)

## 1. État du corpus intégré

- **Corpus V2 intégré (21 documents `.docx`)** : `A1` (`v0.4.0`), `A10` (`v0.2.0`), `A2` (`v0.2.0`), `A3` (`v0.2.0`), `A4` (`v0.2.0`), `A5` (`v0.2.0`), `A7` (`v0.2.0`), `A8` (`v0.2.0`), `B1` (`v0.2.0`), `B2` (`v0.2.0`), `B3` (`v0.2.0`), `B4` (`v0.2.0`), `B5` (`v0.2.0`), `B6` (`v0.2.0`), `B7` (`v0.2.0`), `B8` (`v0.2.0`), `B9` (`v0.2.0`), `B10` (`v0.2.0`), `B11` (`v0.2.0`), `B12` (`v0.2.0`), `B13` (`v0.2.0`).
- **Spécifications de briques** :
  - **Identité (`v0.3`)** : remplacée depuis `TOGOSTACK_export_2026-12-19_Identite_Registres.zip` (plan à 12 chapitres, exigences `IDN-*`, fédération `TogoConnect`, 6 schémas JSON, contrat `openapi/mandats.openapi.yaml` et diagramme `identite-modele-entites`), en conservant la rédaction d'origine et en adaptant uniquement les liens d'actifs et la navigation.
  - **Médiateur d'échange (`v0.1.0`)** : conservée du corpus précédent avec harmonisation des en-têtes et titres selon `Directive.md`.
- **Racine publiée (`docs/`)** : `409` fichiers Markdown répartis sur 8 rubriques (`overview/`, `architecture/`, `building-blocks/`, `ai-native/`, `service-patterns/`, `use-cases/`, `sectoral-implementations/`, `compliance/`), soit `127` pages publiées dans `docs/SUMMARY.md`, `9` manifests `SUMMARY.md` et `273` chapitres vides des 21 briques `À venir` non exposés dans la navigation.
- **Conformité éditoriale (`Directive.md`)** :
  - Rubrique `04` renommée `04. Natif IA` (aucune occurrence d'« IA native »).
  - Suppression de toutes les illustrations `coming-soon.svg` dans `docs/` et application du format `À venir` à trois lignes maximum (`Directive.md` § 8).
  - Suppression des codes de livrables entre parenthèses dans les sommaires, titres et libellés de liens, ainsi que des notes internes de provenance.
  - Suppression des tirets cadratins, listes à puces `**Titre** :` et tournures proscrites.
- **Ressources visuelles mises à jour** : extraction des schémas V2 (`a3-lifecycle.png`, `b1-reference-architecture.png`, `b3-interoperability-flow.png`) dans `docs/assets/` et dans les dossiers `assets/` de chaque espace concerné.
- **Exclusions maintenues** : `togostack-ui-ux-guidelines/` intact et absent de toute navigation ; `_sources/`, `PROMPT_TOGOSTACK_GitBook.md`, `Directive.md` et `TOGOSTACK_export_*.zip` ignorés par `.gitignore` et non suivis dans Git.

## 2. Nouveaux livrables V2 publiés (auparavant « À venir » ou partiels)

| Livrable V2 | Destination dans `docs/` | Règles et exigences intégrées |
|---|---|---|
| `B3` Architecture d'interopérabilité (`v0.2.0`) | `architecture/interoperability.md` | `INT-01` à `INT-18` et schéma d'échange de jeton |
| `B7` Profils de déploiement (`v0.2.0`) et `B12` Architecture embarquée (`v0.2.0`) | `architecture/deployment-profiles.md` | `PRF-01` à `PRF-10` et `EMB-01` à `EMB-15` |
| `B8` Sécurité et sûreté de l'IA (`v0.2.0`) | `ai-native/human-oversight-and-safety.md` | `SUR-01` à `SUR-16` |
| `B9` Résilience, exploitation et support (`v0.2.0`) | `architecture/resilience-and-operations.md` | `RES-01` à `RES-14` |
| `B10` Modèle commun de données et de connaissance (`v0.2.0`) | `architecture/data-architecture.md` | `MOD-01` à `MOD-14` |
| `B11` Patrons de service et d'interface (`v0.2.0`) | `service-patterns/*` | `P-01` à `P-10` et `PAT-01` à `PAT-15` |
| `B13` Espaces de données sectoriels (`v0.2.0`) | `sectoral-implementations/framework.md` | `ESP-01` à `ESP-16` |

## 3. Écarts et manques résiduels relevés (pour arbitrage de l'ATD)

1. **Périmètre des briques : 21 vs 23 (`DA-19`)** : `B1`, `A10` et `DA-19` proposent 21 briques (fusion lac + décisionnel ; retrait de `Backend métier` vers `G9`), tandis que l'arborescence à 23 briques et l'état des lieux `A8` maintiennent les 23 entrées distinctes (`Backend métier`, `Lac et produits de données`, `Décisionnel`). Les 23 répertoires sont maintenus sans arbitrage silencieux.
2. **Divergence de modèle entre `Identité` (`v0.3`) et le corpus V2 (`B4`/`B5`/`B6`)** : `Identité` `v0.3` adopte un modèle à 12 chapitres, les niveaux `OBLIGATOIRE`/`RECOMMANDÉ`/`OPTIONNEL`, les préfixes `IDN-*`, des renvois au `socle-commun` (`SOC-*`, non intégré) et des valeurs entre crochets `[ ]`. `Médiateur d'échange` (`v0.1.0`) reste sur le modèle initial à 13 chapitres (`KF-01`/`CR-01`). Par ailleurs, `briques/registres` (`v0.1`) présent dans le zip n'a pas été intégré conformément au périmètre demandé (remplacement de la seule brique Identité).
3. **Exemple dans `B6 v0.2`** : `ai-native-contract.md` contient la mention « agent d'état civil » héritée de `B6 v0.2` (section 2.4).
4. **Titres de deux chapitres du gabarit (`B4 v0.2` vs slugs historiques)** : `B4 v0.2` nomme les sections 8 et 13 « Exigences transversales propres » et « Tests et autres ressources », alors que les slugs/titres des chapitres `08-cross-cutting-requirements.md` et `13-tests-and-resources.md` d'`Identité` et `Médiateur` restent alignés sur les libellés initiaux pour préserver la stabilité des URL.
5. **Livrables encore absents du dépôt** : `A6`, `A9`, les 21 autres spécifications de la famille `C`, les cas d'usage `D1` à `D7`, les familles `E`, `F`, `G`, `H`, `I` et les extensions sectorielles détaillées `J1` à `J3` (Agriculture à venir, Santé partielle).

## 4. Résultat de validation locale

- `scripts/generate-building-blocks.py` exécuté deux fois de suite de façon idempotente (`created=0, updated=0, unchanged=294, preserved=15`).
- `scripts/validate-docs.py` : `409` fichiers Markdown, `127` pages publiées dans `docs/SUMMARY.md`, `0` orpheline, `0` avertissement, `0` erreur.
- Aucun rendu distant GitBook ni vérification HTTP externe exécutés hors ligne.
