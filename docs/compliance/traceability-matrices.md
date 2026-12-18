# Matrices de traçabilité

État : `Projet` · Mise à jour : `18/12/2026`

## 1. Traçabilité entre doctrine, principes directeurs et exigences

| Engagement de la doctrine | Principes directeurs | Exigences associées |
|---|---|---|
| 1. L'IA prépare, l'humain décide | `P5` | `AGT-12`, `IA-04` |
| 2. Toute décision se conteste devant un humain | `P5` | `AGT-09`, `AGT-13` |
| 3. Jamais plus de droits que la personne servie | `P4` | `IA-03`, `AGT-03`, `SEC-03` |
| 4. Chaque action laisse une trace | `P4` | `IA-05`, `SEC-08`, `SEC-13` |
| 5. Une réponse cite sa source | `P6` | `AGT-07`, `IA-06`, `DAT-03` |
| 6. Aucune démarche ne dépend de l'IA seule | `P1`, `P5` | `QUA-04`, `IA-08` |
| 7. Personne n'est laissé de côté | `P1`, `P7` | `QUA-13`, `QUA-14`, `ARC-09`, `DEP-08` |
| 8. Les données de l'État restent sous son contrôle | `P2`, `P8` | `DAT-12`, `AGT-14`, `AGT-02` |
| 9. Mutualiser sans centraliser | `P2` | `DAT-01`, `DAT-08`, Médiateur d'échange |
| 10. Une règle, plusieurs produits possibles | `P8` | `ARC-06`, `AGT-06`, `DAT-09` |
| 11. On part de l'existant, sans le dispenser de la règle | `P8` | Vagues `V0` à `V2` (`B4`), politique de mise en conformité de l'existant |

## 2. Synthèse des ensembles d'exigences et de règles du référentiel

| Corpus | Préfixes et volumes | Modes de vérification | Source dans le portail |
|---|---|---|---|
| Architecture de référence | `REF-01` à `REF-10` (10) | Revue, Audit, Test | [Architecture de référence](../architecture/reference-architecture.md) |
| Principes directeurs | `PRI-01` à `PRI-06` (6) | Revue | [Principes directeurs](../overview/guiding-principles.md) |
| Architecture d'interopérabilité | `INT-01` à `INT-18` (18) | Test, Revue, Audit | [Architecture d'interopérabilité](../architecture/interoperability.md) |
| Cadre de spécification | `CAD-01` à `CAD-14` (14) | Revue, Test | [Cadre de spécification](../architecture/specification-framework.md) |
| Exigences transversales | `ARC` (13), `SEC` (15), `DAT` (16), `QUA` (14), `DEP` (8) : 66 exigences (`V0` à `V2`) | Test, Revue, Audit | [Exigences transversales](../architecture/cross-cutting-requirements.md) |
| Contrat natif IA | `IA` (13), `AGT` (14) : 27 exigences (`V0`) | Test, Revue, Audit | [Contrat natif IA](../ai-native/ai-native-contract.md) |
| Profils de déploiement | `PRF-01` à `PRF-10` (10) | Revue, Audit, Test | [Profils de déploiement](../architecture/deployment-profiles.md) |
| Sécurité et sûreté de l'IA | `SUR-01` à `SUR-16` (16) | Test, Revue, Audit | [Sécurité, sûreté et supervision humaine de l'IA](../ai-native/human-oversight-and-safety.md) |
| Résilience, exploitation et support | `RES-01` à `RES-14` (14) | Audit, Test, Revue | [Résilience, exploitation et support](../architecture/resilience-and-operations.md) |
| Modèle commun de données et de connaissance | `MOD-01` à `MOD-14` (14) | Test, Revue, Audit | [Modèle commun de données et de connaissance](../architecture/data-architecture.md) |
| Patrons de service et d'interface | `PAT-01` à `PAT-15` (15) | Test, Revue | [Patrons de service et d'interface](../service-patterns/README.md) |
| Architecture embarquée | `EMB-01` à `EMB-15` (15) | Test, Revue, Audit | [Architecture embarquée](../architecture/deployment-profiles.md#seconde-partie-architecture-embarquee-pour-les-environnements-contraints) |
| Espaces de données sectoriels | `ESP-01` à `ESP-16` (16) | Revue, Audit, Test | [Espaces de données sectoriels](../sectoral-implementations/framework.md) |
| Gouvernance, processus, contribution, glossaire, registre, existant | `GOV` (24), `PRO` (30), `CTB` (15), `GLO` (6), `REG` (8), `EXI` (6) | Revue, Test, Audit | [Vue d'ensemble](../overview/README.md) |

## 3. Traçabilité vers les systèmes en production

La matrice des écarts sur les plateformes du socle (`e-ID`, `RSIA`, `GNDAD`, `GouvCheck`, `Keycloak`, `GED`) figure dans l'[État des lieux de l'existant](../overview/existing-landscape.md).
