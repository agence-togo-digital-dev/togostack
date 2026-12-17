# Matrices de traçabilité

> **Sources :** `A1 v0.3`, `B2 v0.1`, `B4`/`B5`/`B6 v0.1`, `A8 v0.1` · **Disponibilité :** `Documentée` (état de travail `Projet`, à compléter au fil des spécifications de briques)

## 1. Traçabilité Doctrine (`A1`) et Principes (`B2`) → Exigences (`B5`, `B6`)

| Source | Engagement / Principe | Exigences associées |
|---|---|---|
| `A1` Eng. 1 / `B2 P5` | L'IA prépare, l'humain décide | `AGT-12`, `IA-04`, `IA-08`, `AGT-09`, `AGT-13`, `QUA-04` |
| `A1` Eng. 2 | Toute décision se conteste devant un humain | `AGT-09`, `AGT-13` |
| `A1` Eng. 3 / `B2 P4` | Jamais plus de droits que la personne servie | `IA-03`, `AGT-03`, `SEC-03`, `SEC-04`, `SEC-09`, `IA-12` |
| `A1` Eng. 4 / `B2 P6*` | Chaque action laisse une trace (*rattachement `P6` en hypothèse*) | `IA-05`, `IA-06`, `AGT-07`, `SEC-08`, `SEC-13`, `SEC-14` |
| `A1` Eng. 5 | Une réponse cite sa source | `AGT-07`, `IA-06`, `DAT-03` |
| `A1` Eng. 6 | Aucune démarche ne dépend de l'IA seule | `QUA-04`, `IA-08` |
| `A1` Eng. 7 | Personne n'est laissé de côté | `QUA-13`, `QUA-14`, `ARC-09`, `DEP-08` |
| `A1` Eng. 8 | Les données de l'État restent sous son contrôle | `DAT-12`, `AGT-14`, `AGT-02` |
| `A1` Eng. 9 / `B2 P2` | Mutualiser n'est pas centraliser ; producteur responsable | `DAT-01`, `DAT-06`, `DAT-07`, `DAT-08`, `DAT-16` |
| `A1` Eng. 10 / `B2 P8` | Une règle, plusieurs produits possibles ; réversibilité | `ARC-05`, `ARC-06`, `ARC-07`, `AGT-06`, `DAT-09` |
| `A1` Eng. 11 | On part de l'existant, sans le dispenser de la règle | Vagues `V0`–`V2`, `EXI-01`–`EXI-06`, politique `F11` |
| `B2 P1` | Conserver les mêmes interfaces entre profils | `DEP-01`, `DEP-02`, `DEP-04` |
| `B2 P3` | Fédérer les identités par des normes ouvertes | `SEC-01`, `SEC-02`, `DA-36` |
| `B2 P7` | Préserver le service local en cas de coupure | `QUA-05`, `DEP-08` |

## 2. Synthèse des exigences par mode de vérification et vague (`B4`, `B5`, `B6`)

| Corpus | Nombre d'exigences | Vague par défaut | Modes de vérification |
|---|---|---|---|
| Architecture (`ARC`) | 13 (`ARC-01`..`13`) | `V1` (`ARC-12`, `ARC-13` en `V2`) | Test, Revue, Audit |
| Sécurité (`SEC`) | 15 (`SEC-01`..`15`) | `V0` (`SEC-06`, `SEC-13` en `V1`) | Test, Revue, Audit |
| Données (`DAT`) | 16 (`DAT-01`..`16`) | `V1` (`DAT-02/03/05/11/14` en `V2`) | Test, Revue, Audit |
| Qualité (`QUA`) | 14 (`QUA-01`..`14`) | `V1` (`QUA-05`, `QUA-08` en `V2`) | Test, Revue, Audit |
| Déploiement (`DEP`) | 8 (`DEP-01`..`08`) | `V2` | Test, Revue, Audit |
| Contrat IA briques (`IA`) | 13 (`IA-01`..`13`) | `V0` | Test, Revue |
| Contrat IA agents (`AGT`) | 14 (`AGT-01`..`14`) | `V0` | Test, Revue, Audit |

## 3. Traçabilité vers les systèmes en production (`A8`)

Voir la matrice des écarts sur les plateformes du socle (`e-ID`, `RSIA`, `GNDAD`, `GouvCheck`, `Keycloak`, `GED`) dans [État des lieux de l'existant (A8)](../overview/existing-landscape.md#matrice-des-ecarts-sur-les-plateformes-du-socle).
