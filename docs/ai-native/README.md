# IA native

`togostack-cfr-ia` · Version 0.1.0 · Statut : Projet

## En bref

Dans la TOGOSTACK, l'intelligence artificielle n'est pas un assistant posé sur des écrans existants : toute brique et tout service sont conçus pour que des **agents IA** puissent agir au nom des usagers et des agents publics, par des interfaces normalisées, avec des **droits délégués**, des **traces immuables** et une **validation humaine** des décisions et actions irréversibles.

Le principe directeur est simple : **le contrôle est dans le système, pas dans le modèle**.

## Trois piliers de l'architecture native IA

1. **Services ouverts par contrat (`IA-01` à `IA-13`)** : chaque brique expose un connecteur MCP unique, décrit ses outils en français, distingue les actions irréversibles et vérifie les droits sur l'identité déléguée de l'usager.
2. **Exécution encadrée des agents IA (`AGT-01` à `AGT-14`)** : tout agent est inscrit au registre avant sa mise en service, passe par la passerelle nationale de modèles, respecte des plafonds stricts et cite ses sources validées.
3. **Décision réservée à l'humain (`P5`, `IA-04`, `AGT-12`)** : l'IA prépare ; un agent public décide, motive et peut corriger ou refuser. Toute démarche reste réalisable sans IA (`QUA-04`, `IA-08`).

## Sommaire de la rubrique

- [Contrat natif IA](ai-native-contract.md) — les 27 exigences applicables aux briques (`IA-01` à `IA-13`) et aux agents IA (`AGT-01` à `AGT-14`)
- [Protocoles MCP et A2A](protocols-mcp-a2a.md) — connecteurs MCP, cartes d'agents A2A et découverte des ressources
- [Gestion du contexte, délégation et contrôle des actions](context-and-delegation.md) — identité déléguée, chaîne de délégation, séparation données/consignes et plafonds
- [Supervision humaine, sécurité et sûreté de l'IA](human-oversight-and-safety.md) — garde-fous, validation humaine, contestation et souveraineté des données
- [Observabilité, traçabilité et évaluation](observability-and-evaluation.md) — traces communes, coûts, jeux d'essai et évaluation en langues nationales

## Briques d'intelligence artificielle

Les spécifications fonctionnelles propres à chaque brique IA relèvent de la rubrique [Briques](../building-blocks/README.md) :

- [Base de connaissance fédérée](../building-blocks/knowledge-base/README.md) (`togostack-bb-connaissance`)
- [Passerelle de modèles et d'outils](../building-blocks/ai-gateway/README.md) (`togostack-bb-passerelle`)
- [Registre des agents](../building-blocks/agent-registry/README.md) (`togostack-bb-registre`)
- [Concepteur d'agents et de serveurs MCP](../building-blocks/agent-builder/README.md) (`togostack-bb-concepteur`)
- [Observabilité et sûreté de l'IA](../building-blocks/ai-observability/README.md) (`togostack-bb-surete`)
