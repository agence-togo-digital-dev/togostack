# Supervision humaine, sécurité et sûreté de l'IA (B8)

Exigences associées : `IA-04`, `AGT-05`, `AGT-09`, `AGT-10`, `AGT-12`, `AGT-13`, `AGT-14`

## En bref

La sûreté de l'IA dans la TOGOSTACK repose sur des garde-fous inscrits dans le système d'exécution plutôt que sur la seule confiance dans un modèle. Aucun agent IA ne peut prendre seul une décision affectant les droits d'un usager, ni fonctionner sans homologation et sans base de connaissance validée.

## Supervision humaine et droits des usagers

- **Décision humaine (`AGT-12`, `P5`)** : toute décision affectant les droits d'un usager est prise et motivée par un agent public ; l'agent IA la prépare.
- **Transparence et escalade (`AGT-09`)** : l'usager est informé qu'il échange avec un agent IA et peut à tout moment demander un interlocuteur humain.
- **Droit de contestation (`AGT-13`)** : l'usager peut contester auprès d'un agent public toute décision préparée par un agent IA.
- **Voie sans IA (`QUA-04`, `IA-08`)** : toute démarche reste réalisable sans recourir à un agent IA.

## Homologation, tiers et souveraineté des données

- **Homologation préalable (`AGT-05`)** : aucun agent IA n'est ouvert sans homologation ni sur un périmètre dont la [Base de connaissance fédérée](../building-blocks/knowledge-base/README.md) n'est pas peuplée et validée.
- **Agents d'acteurs tiers (`AGT-10`)** : habilités avec leur organisation via [Habilitation des tiers](../building-blocks/third-party-accreditation/README.md) et limités à leur espace sectoriel.
- **Non-réutilisation et hébergement (`AGT-14`, `DAT-12`, `AGT-02`)** : aucun fournisseur de modèle ne réutilise les données ou échanges de l'administration (notamment pour l'entraînement) ; les données personnelles et sensibles restent hébergées au Togo et les appels passent par la [Passerelle de modèles et d'outils](../building-blocks/ai-gateway/README.md) (hors dérogation du profil Confidentiel).

## Campagnes de tests de sûreté et homologation

![Spécification en préparation](assets/coming-soon.svg)

Les spécifications détaillées relatives aux campagnes de tests de sûreté, aux seuils d'alerte et aux procédures d'homologation seront publiées sur cette page. Consulter également la brique [Observabilité et sûreté de l'IA](../building-blocks/ai-observability/README.md).
