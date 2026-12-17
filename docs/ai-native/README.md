# IA native

> **Identifiant du contrat :** `togostack-cfr-ia` · **Livrables :** `A1 v0.3`, `B6 v0.1`, `B8` (À venir) · **État A3 :** `Projet` (non validé) · **Disponibilité :** `Partielle` (contrat B6 documenté ; spécifications détaillées B8 et briques IA à venir)

## En bref

Dans la TOGOSTACK, l'intelligence artificielle n'est pas un assistant posé sur des écrans existants : toute brique et tout service sont conçus pour que des **agents IA** puissent agir au nom des usagers et des agents publics, par des interfaces normalisées, avec des **droits délégués**, des **traces immuables** et une **validation humaine** des décisions et actions irréversibles.

Le principe directeur est simple : **le contrôle est dans le système, pas dans le modèle**.

## Trois piliers de l'architecture native IA

1. **Services ouverts par contrat (`IA-01` à `IA-13`)** : chaque brique expose un connecteur MCP unique, décrit ses outils en français, distingue les actions irréversibles et vérifie les droits sur l'identité déléguée de l'usager.
2. **Exécution encadrée des agents IA (`AGT-01` à `AGT-14`)** : tout agent est inscrit au registre avant sa mise en service, passe par la passerelle nationale de modèles, respecte des plafonds stricts et cite ses sources validées.
3. **Décision réservée à l'humain (`P5`, `IA-04`, `AGT-12`)** : l'IA prépare ; un agent public décide, motive et peut corriger ou refuser. Toute démarche reste réalisable sans IA (`QUA-04`, `IA-08`).

## Navigation dans la rubrique IA native

| Page | Contenu principal | Disponibilité |
|---|---|---|
| [Contrat natif IA (B6)](ai-native-contract.md) | Les 27 exigences intangibles `IA-01..13` (briques) et `AGT-01..14` (agents) | `Documentée` |
| [Protocoles MCP et A2A](protocols-mcp-a2a.md) | Connecteurs MCP, cartes d'agents A2A, métadonnées de ressource et versionnement | `Documentée` (détails B3 à venir) |
| [Gestion du contexte, délégation et contrôle des actions](context-and-delegation.md) | Identité déléguée, chaîne de délégation, séparation données/consignes, plafonds | `Documentée` |
| [Supervision humaine, sécurité et sûreté de l'IA (B8)](human-oversight-and-safety.md) | Garde-fous, validation humaine, contestation, souveraineté des modèles (`B8` à venir) | `Partielle` |
| [Observabilité, traçabilité et évaluation](observability-and-evaluation.md) | Traces communes, coûts, jeux d'essai et évaluation en langues nationales (`G8`) | `Partielle` |

## Briques d'intelligence artificielle (comportements fonctionnels propres)

Les comportements fonctionnels, contrats d'interface et exigences `FR` propres à chaque brique IA relèvent de la rubrique [Briques](../building-blocks/README.md) :

- [Base de connaissance fédérée](../building-blocks/knowledge-base/README.md) (`togostack-bb-connaissance`)
- [Passerelle de modèles et d'outils](../building-blocks/ai-gateway/README.md) (`togostack-bb-passerelle`)
- [Registre des agents](../building-blocks/agent-registry/README.md) (`togostack-bb-registre`)
- [Concepteur d'agents et de serveurs MCP](../building-blocks/agent-builder/README.md) (`togostack-bb-concepteur`)
- [Observabilité et sûreté de l'IA](../building-blocks/ai-observability/README.md) (`togostack-bb-surete`)
