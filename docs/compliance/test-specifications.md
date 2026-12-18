# Spécifications des tests

État : `Projet` · Mise à jour : `18/12/2026`

Toute brique est livrée avec sa suite de tests automatisés publique et rejouable sans outil propriétaire (`QUA-08`), couvrant l'ensemble des exigences `DOIT` et `NE DOIT PAS` vérifiées par test (`CAD-12`, `PRO-10`).

| Brique ou domaine | Suite de tests documentée | Couverture |
|---|---|---|
| [Identité et délégation](../building-blocks/identity/13-tests-and-resources.md) | 6 familles (`Contrat`, `Délégation`, `Refus`, `Résilience`, `Preuve`, `Cycle de vie`) et 12 scénarios (`T-01` à `T-12`) | `togostack-bb-identite` (`0.1.0`) |
| [Médiateur d'échange](../building-blocks/information-mediator/13-tests-and-resources.md) | 18 scénarios (`T-01` à `T-18`) couvrant `FR-01` à `FR-40` et `CR-01` à `CR-06` | `togostack-bb-mediateur` (`0.1.0`) |
| Outillage de test et 21 autres briques | Application de test automatisée et plans de tests par brique | `À venir` |
