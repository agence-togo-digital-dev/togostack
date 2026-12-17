# Contrat natif IA (B6)

> **Identifiant :** `togostack-cfr-ia` · **Livrable :** B6 du catalogue · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` (rédigé le 26 novembre 2026 ; non validé) · **Disponibilité :** `Documentée`

## En bref

Le contrat natif IA fixe les **27 exigences** qui distinguent une administration simplement dématérialisée d'une administration native IA : **13 exigences** applicables à toute brique (`IA-01` à `IA-13`) et **14 exigences** applicables à tout agent IA (`AGT-01` à `AGT-14`).

Conformément au [Cadre de spécification (B4)](../architecture/specification-framework.md) et à `DA-13`, les exigences `Doit` de cette partie sont **intangibles** par défaut : aucune brique ni extension sectorielle ne peut les affaiblir. En régime d'application sur l'existant, elles relèvent de la vague **`V0`** (dès la publication).

## 1. Ce que toute brique offre à un agent IA (`IA-01` à `IA-13`)

Un agent IA doit pouvoir utiliser n'importe quelle brique sans intégration spécifique, et sans jamais obtenir plus de droits que l'usager qu'il sert.

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `IA-01` | Doit | La brique publie au catalogue un connecteur MCP unique, qui couvre ses fonctions ouvertes aux agents | Test | R 5, § 5 |
| `IA-02` | Doit | Chaque outil du connecteur est décrit en français : objet, paramètres, et effet classé en lecture, écriture ou action irréversible | Test | Nouveau |
| `IA-03` | Doit | Le connecteur agit avec l'identité déléguée de l'usager ; la brique applique ses propres droits | Test | § 5 |
| `IA-04` | Doit | Un outil à effet irréversible déclenche une validation humaine dans le moteur de workflow ; l'agent ne peut pas la contourner | Test | P 5 |
| `IA-05` | Doit | Chaque appel d'un agent laisse une trace au format commun : agent, usager, outil, données consultées | Test | R 8 |
| `IA-06` | Doit | Toute donnée renvoyée à un agent porte sa source, sa date et son niveau de classification | Test | Nouveau |
| `IA-07` | Doit | La brique limite le débit et le volume des appels de chaque agent | Test | Nouveau |
| `IA-08` | Doit | Toute fonction offerte à un agent reste accessible par l'interface ordinaire | Test | § 8 |
| `IA-09` | Devrait | Une erreur renvoyée à un agent dit sa cause et l'action possible | Test | Nouveau |
| `IA-10` | Doit | Une brique qui héberge un agent publie sa carte d'agent A2A signée | Test | R 5 |
| `IA-11` | Doit | Les contenus saisis par des tiers sont renvoyés à l'agent comme des données, distinctes des consignes du connecteur | Revue | Nouveau |
| `IA-12` | Devrait | Un jeton délégué à un agent est lié à son détenteur, par preuve de possession (DPoP) ou par certificat client | Test | Nouveau |
| `IA-13` | Doit | Les protocoles MCP et A2A sont appliqués dans la version désignée par l'acte de publication, qui peut aussi désigner un protocole successeur | Revue | Nouveau |

## 2. Ce que tout agent IA respecte (`AGT-01` à `AGT-14`)

Le contrôle est dans le système, pas dans le modèle : ces exigences s'appliquent à l'exécution, quelle que soit la décision du modèle.

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `AGT-01` | Doit | L'agent est inscrit au registre avant sa mise en service, avec son propriétaire, son périmètre et ses outils | Test | § 4 |
| `AGT-02` | Doit | Tout appel à un modèle passe par la passerelle nationale, sauf dérogation du profil Confidentiel | Audit | § 4 |
| `AGT-03` | Doit | Un sous-agent n'a jamais plus de droits que l'agent qui l'a lancé | Test | R 7 |
| `AGT-04` | Doit | L'agent a des plafonds d'étapes, de sous-agents et de dépense par demande | Test | R 10 |
| `AGT-05` | Doit | Aucun agent n'est ouvert sans homologation, ni sur un périmètre dont la base n'est pas peuplée et validée | Revue | R 9 |
| `AGT-06` | Doit | Le modèle peut être remplacé derrière la passerelle sans modifier l'agent | Test | § 8 |
| `AGT-07` | Doit | Une réponse fondée sur la base de connaissance cite sa source et son niveau | Test | § 5 du rapport |
| `AGT-08` | Doit | L'agent traite tout contenu lu comme une donnée, jamais comme une consigne | Test | Nouveau |
| `AGT-09` | Doit | L'usager est informé qu'il échange avec un agent IA et peut demander un interlocuteur humain | Revue | Nouveau |
| `AGT-10` | Doit | Un agent d'un acteur tiers est habilité avec son organisation ; son périmètre se limite à l'espace sectoriel où il est admis | Test | Nouveau |
| `AGT-11` | Devrait | L'agent est réévalué sur un jeu d'essai avant tout changement de modèle ou de consignes | Revue | Nouveau |
| `AGT-12` | Doit | Une décision qui affecte les droits d'un usager est prise et motivée par un agent public ; l'agent IA ne fait que la préparer | Revue | Nouveau |
| `AGT-13` | Doit | L'usager peut contester auprès d'un agent public toute décision préparée par un agent IA | Revue | Nouveau |
| `AGT-14` | Doit | Le fournisseur d'un modèle ne réutilise ni les données ni les échanges de l'administration, notamment pour entraîner ses modèles | Revue | Nouveau |

## Points ouverts liés au contrat natif IA

- **`DA-28`** : format commun des traces (`IA-05`, `QUA-06` ; OpenTelemetry candidat).
- **`DA-30`** : plafonds par défaut d'étapes, de sous-agents et de dépense (`AGT-04`).
- **Réserve source (`B4_B5_B6`)** : les exigences marquées « Nouveau » sont des propositions de bonne pratique soumises à validation du comité d'architecture.
