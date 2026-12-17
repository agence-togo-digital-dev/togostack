# Spécifications des tests

> **Livrables :** `F2`, `F3`, `F4` (Application de test et tableau des résultats) · **Exigence :** `QUA-08` · **Disponibilité :** `Partielle` (plans de tests documentés pour Identité et Médiateur ; outil `F4` et suites exécutables à venir)

## En bref

Toute brique doit être livrée avec ses tests automatisés, rejouables sans outil propriétaire (`QUA-08`), couvrant l'ensemble des exigences `Doit` vérifiées par test (`B4 § 1.4`, `PRO-10`). Aucun test automatisé n'a encore été exécuté à ce stade.

## Plans de tests disponibles

- **[Identité et délégation — Section 13](../building-blocks/identity/13-tests-and-resources.md)** (`togostack-bb-identite` `v0.1`) : 6 familles de tests (`Contrat`, `Délégation`, `Refus`, `Résilience`, `Preuve`, `Cycle de vie`) et 12 scénarios décisifs (`T-01` à `T-12`).
- **[Médiateur d'échange — Section 13](../building-blocks/information-mediator/13-tests-and-resources.md)** (`togostack-bb-mediateur` `v0.1.0`) : 18 scénarios (`T-01` à `T-18`) couvrant `FR-01` à `FR-40` et `CR-01` à `CR-06` (profil événementiel évalué séparément).

L'application de test (`F4`) et les suites automatisées des 21 autres briques restent **À venir**.

![Outil de test et suites automatisées F4 à venir](assets/coming-soon.svg)
