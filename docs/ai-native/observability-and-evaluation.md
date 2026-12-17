# Observabilité, traçabilité et évaluation

> **Exigences et livrables associés :** `IA-05`, `IA-06`, `AGT-07`, `AGT-11`, `G8`, `DA-28` · **Disponibilité :** `Partielle` (règles `B6` et projet Voix du Togo documentés ; banc d'évaluation `G8` et brique sûreté à venir)

## En bref

Chaque appel effectué par un agent IA laisse une trace immuable permettant de reconstituer qui a agi, pour quel usager, avec quel outil et sur quelles données. Avant toute mise en service ou modification de modèle ou de consignes, l'agent est évalué sur un jeu d'essai.

## Traçabilité et citation des sources

- **Traces au format commun (`IA-05`, `QUA-06`, `SEC-08`, `SEC-13`)** : chaque appel d'agent enregistre l'identifiant de l'agent IA, l'usager, l'outil appelé et les données consultées, dans un journal protégé contre toute modification (`OpenTelemetry` candidat au titre de la décision ouverte `DA-28`).
- **Citation vérifiable (`AGT-07`, `IA-06`, `DAT-03`)** : toute réponse fondée sur la [Base de connaissance fédérée](../building-blocks/knowledge-base/README.md) cite sa source, sa date et son niveau de classification.
- **Supervision opérationnelle** : le suivi des coûts, performances, dérives et anomalies relève de la brique [Observabilité et sûreté de l'IA](../building-blocks/ai-observability/README.md) (axe 5 du plan de travail 2027).

## Évaluation des agents et des modèles en langues nationales (`AGT-11`, `G8`)

- **Réévaluation sur jeu d'essai (`AGT-11`)** : un agent IA devrait être réévalué sur un jeu d'essai représentatif avant tout changement de modèle derrière la [Passerelle de modèles et d'outils](../building-blocks/ai-gateway/README.md) ou modification de ses consignes.
- **Évaluation en langues nationales (`A1 v0.3`, `G8`)** : la qualité des modèles en éwé, en kabiyè et dans les autres langues nationales n'étant pas acquise a priori, le projet *Voix du Togo* porté par le Togo AI Lab collecte au moins 50 heures de voix validées et 6 000 phrases traduites par langue (à commencer par l'éwé, le kabiyè et le moba). Une évaluation par langue sur le banc `G8` est requise avant l'ouverture de tout service vocal, le français restant toujours disponible.

![Spécification détaillée du banc d'évaluation G8 à venir](assets/coming-soon.svg)

Voir également [Patrons de services — Interfaces conversationnelles](../service-patterns/conversational-interfaces.md) et [Cas d'usage — Accueil vocal en langue nationale](../use-cases/offline-national-language-voice.md).
