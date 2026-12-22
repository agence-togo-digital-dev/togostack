# Spécifications des tests

État : `Projet` · Mise à jour : `18/12/2026`

Toute brique est livrée avec sa suite de tests automatisés publique et rejouable sans outil propriétaire (`QUA-08`), couvrant l'ensemble des exigences `DOIT` et `NE DOIT PAS` vérifiées par test (`CAD-12`, `PRO-10`).

| Brique ou domaine | Suite de tests documentée | Couverture |
|---|---|---|
| [Identité](../building-blocks/identity/README.md) | Modèle de données et API de service (`v0.5`) ; schémas `correspondance-*` / `jeton-agent` et `openapi/identite.openapi.yaml` à joindre | `togostack-bb-identite` (`0.5`) |
| [Échange de données](../building-blocks/information-mediator/README.md) | Spécification `ECH` (`v0.2`), modèle de données et API RSIA (`openapi/echange.openapi.yaml` et schémas `ECH` à joindre) | `togostack-bb-mediateur` (`0.2`) |
| Autres briques validées et outillage | 11 autres briques publiées au catalogue (`SIG`, `REG`, `DEM`, `PAI`, `NOT`, `ARC`, `CAT`, `LAC`, `DEC`, `ESP`, `CAG`) | `Projet` |
