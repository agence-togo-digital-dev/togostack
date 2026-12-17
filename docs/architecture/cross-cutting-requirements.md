# Exigences transversales (B5)

> **Identifiant :** `togostack-cfr` · **Livrable :** B5 du catalogue · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` (rédigé le 26 novembre 2026 ; non validé) · **Disponibilité :** `Documentée`

## En bref

Les exigences transversales s'appliquent à toute brique de la TOGOSTACK, en cinq thèmes : architecture (`ARC`), sécurité (`SEC`), données (`DAT`), qualité (`QUA`) et déploiement (`DEP`). Une brique ne répète pas ces exigences ; elle n'inscrit en section 8 que ce qu'elle étend ou remplace.

> **Écart de comptage constaté dans la source (`B4_B5_B6_Cadre_exigences_transversales_et_contrat_IA_v0.1.docx`) :** le tableau d'introduction de B4/B5/B6 et `Presentation_TOGOSTACK_v0.1.docx` annoncent « **56 exigences communes** », alors que les cinq tableaux de la Partie 2 contiennent effectivement **66 exigences** (`13 ARC + 15 SEC + 16 DAT + 14 QUA + 8 DEP`). Toutes les 66 exigences sont conservées intégralement ci-dessous et cet écart est consigné sans modification silencieuse.

La colonne « Origine » renvoie au cadre de référence `v0.1` (`P` principe, `R` règle commune, `§` section) ou indique `Nouveau` pour une proposition.

## 1. Architecture et interfaces (`ARC-01` à `ARC-13`)

Une brique se définit par ses interfaces, pas par son produit : c'est ce qui la rend remplaçable.

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `ARC-01` | Doit | La brique expose toutes ses fonctions par une API décrite au format OpenAPI, version 3 ou supérieure, ou par renvoi à une norme publique qui la définit | Test | Nouveau |
| `ARC-02` | Doit | La brique n'accède jamais directement à la base de données d'une autre brique ; elle passe par ses interfaces publiées | Revue | Nouveau |
| `ARC-03` | Doit | Un échange entre deux administrations passe par la brique Médiateur d'échange (`togostack-bb-mediateur`) ; un échange interne à une administration n'est pas tenu d'y passer | Audit | § 5 |
| `ARC-04` | Doit | Un acteur extérieur à l'administration passe par le point d'accès des tiers | Audit | Décision du 26 nov. 2026 |
| `ARC-05` | Doit | L'API est versionnée ; la version majeure précédente reste servie pendant un délai fixé après la publication de la suivante | Test | Nouveau |
| `ARC-06` | Doit | Aucune exigence de la brique ne dépend d'un produit ou d'un éditeur ; le produit peut être remplacé sans modifier les briques voisines | Revue | P 8 |
| `ARC-07` | Devrait | L'implémentation est un logiciel libre ; tout écart est justifié | Revue | P 8 |
| `ARC-08` | Doit | Les échanges utilisent les formats communs : encodage UTF-8, dates ISO 8601 en temps universel, identifiants uniques stables | Test | Nouveau |
| `ARC-09` | Devrait | Les interfaces pour l'usager sont en français et leurs textes sont séparés du code, pour être traduits dans les langues nationales | Revue | Nouveau |
| `ARC-10` | Devrait | Une erreur renvoie un code, un message et la cause, dans une forme commune à toutes les briques | Test | Nouveau |
| `ARC-11` | Doit | Le point d'accès des tiers repose sur un réseau dédié et sur une authentification TLS du serveur et du client | Audit | Décision du 26 nov. 2026 |
| `ARC-12` | Devrait | Les API suivent les conventions communes : pagination, filtrage, idempotence des opérations d'écriture | Test | Nouveau |
| `ARC-13` | Devrait | Une brique signale ses changements d'état par des événements au format commun, publiés par le médiateur d'échange | Test | Nouveau |

## 2. Sécurité et identité (`SEC-01` à `SEC-15`)

Aucune brique ne gère sa propre identité, et chacune applique elle-même les droits à chaque appel. Les exigences `Doit` de ce thème sont **intangibles** (`DA-13`).

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `SEC-01` | Doit | L'authentification est déléguée à la brique Identité et délégation (`togostack-bb-identite`) | Test | R 6 |
| `SEC-02` | Doit | Les échanges d'identité suivent OAuth 2.0 et OpenID Connect, appliqués selon les bonnes pratiques de sécurité de la RFC 9700 : PKCE obligatoire, flux implicite et flux par mot de passe interdits | Test | P 3 |
| `SEC-03` | Doit | La brique vérifie les droits à chaque appel, sur l'identité de l'usager final et non sur un compte technique partagé | Test | P 4 |
| `SEC-04` | Doit | Une organisation tierce n'accède à la brique qu'après habilitation, avec un certificat délivré par l'autorité désignée | Audit | Décision du 26 nov. 2026 |
| `SEC-05` | Doit | Tout échange est chiffré en transit, avec les paramètres fixés par l'ANCy | Test | Nouveau |
| `SEC-06` | Doit | Les données classées sensibles sont chiffrées au repos | Audit | Nouveau |
| `SEC-07` | Doit | Aucun secret ne figure dans le code ni dans une configuration versionnée | Test | Nouveau |
| `SEC-08` | Doit | Chaque accès et chaque action sont journalisés au format commun | Test | R 8 |
| `SEC-09` | Doit | Un compte technique n'a que les droits nécessaires à sa fonction | Audit | Nouveau |
| `SEC-10` | Doit | Un correctif de sécurité est appliqué dans le délai fixé pour la classe de service de la brique | Audit | § 8 |
| `SEC-11` | Devrait | Un test d'intrusion précède l'homologation de tout système exposé | Revue | Nouveau |
| `SEC-12` | Devrait | La liste des composants logiciels et de leurs versions est publiée avec chaque version | Revue | Nouveau |
| `SEC-13` | Doit | Le journal est protégé contre toute modification, par scellement ou par stockage en écriture seule | Audit | R 8 |
| `SEC-14` | Doit | Le journal est conservé pendant la durée fixée pour chaque type d'événement | Revue | R 8 |
| `SEC-15` | Doit | Un incident de sécurité est signalé aux autorités compétentes, ANCy et IPDCP selon le cas, dans le délai fixé | Revue | Nouveau |

## 3. Données et connaissance (`DAT-01` à `DAT-16`)

Chaque donnée a un propriétaire, un classement et un seul lieu de référence ; un agent IA ne s'appuie que sur une donnée dont on sait d'où elle vient.

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `DAT-01` | Doit | Toute donnée et tout document ont un propriétaire désigné : l'administration qui les produit | Revue | P 2 |
| `DAT-02` | Doit | Toute connaissance publiée porte la fiche de métadonnées commune et un thème de la taxonomie nationale | Test | R 1 |
| `DAT-03` | Doit | Une connaissance n'est publiée qu'après validation par le responsable données de son producteur | Test | R 2 |
| `DAT-04` | Doit | Toute donnée est classée selon la grille nationale de classification | Revue | § 11 |
| `DAT-05` | Doit | Tout produit de données est déclaré au catalogue national | Test | § 5 |
| `DAT-06` | Doit | Chaque type de document ou de donnée a un seul système maître ; les autres systèmes y renvoient | Revue | § 5 |
| `DAT-07` | Doit | Une donnée de référence est lue dans son registre de référence ; une copie locale est permise si elle est datée et rafraîchie | Revue | Nouveau |
| `DAT-08` | Doit | Un traitement de données personnelles respecte la loi n° 2019-014 : finalité déclarée, données limitées au nécessaire, consentement vérifié quand il est requis | Audit | Nouveau |
| `DAT-09` | Doit | Les données et les documents sont exportables en entier dans des formats ouverts | Test | § 8 |
| `DAT-10` | Doit | Une durée de conservation est fixée pour chaque type de document ; à l'échéance, il est versé à l'archivage ou détruit | Revue | Nouveau |
| `DAT-11` | Doit | L'index et les métadonnées remontent au niveau national | Test | R 3 |
| `DAT-12` | Doit | Les données personnelles et les données classées sensibles sont hébergées au Togo, sauf dérogation écrite | Audit | Nouveau |
| `DAT-13` | Doit | Un traitement de données personnelles à risque élevé fait l'objet d'une analyse d'impact avant sa mise en service | Revue | Nouveau |
| `DAT-14` | Doit | Un contenu ne remonte au niveau national que s'il est validé et de portée générale | Test | R 3 |
| `DAT-15` | Doit | La norme nationale s'impose aux niveaux inférieurs | Revue | R 4 |
| `DAT-16` | Devrait | Les échanges utilisent les identifiants nationaux quand ils existent : identifiant de l'e-ID pour une personne, numéro d'immatriculation pour une entreprise | Revue | Nouveau |

## 4. Qualité, résilience et exploitation (`QUA-01` à `QUA-14`)

Une panne du niveau central doit ralentir une administration sans l'arrêter, et aucune démarche ne doit dépendre d'un agent IA seul.

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `QUA-01` | Doit | La brique déclare sa classe de service : Critique, Importante ou Standard | Revue | § 8 |
| `QUA-02` | Doit | Une brique de classe Critique est redondée, et sa bascule est testée | Audit | § 8 |
| `QUA-03` | Doit | Les bases et les configurations sont sauvegardées hors site ; la restauration est testée à intervalle fixe | Audit | § 8 |
| `QUA-04` | Doit | Toute démarche reste réalisable sans agent IA | Test | § 8 |
| `QUA-05` | Doit | Les briques locales d'une administration continuent de fonctionner quand le niveau central est injoignable ; seuls les échanges avec ce niveau sont suspendus | Test | P 7 |
| `QUA-06` | Doit | La brique publie son état de santé, ses mesures et ses traces au format commun | Test | R 8 |
| `QUA-07` | Doit | La documentation d'installation, d'exploitation et d'interface est fournie en français | Revue | Nouveau |
| `QUA-08` | Doit | La brique est livrée avec ses tests automatisés, rejouables sans outil propriétaire | Test | § 10 |
| `QUA-09` | Devrait | Les interfaces pour l'usager respectent le niveau AA des règles d'accessibilité WCAG 2.1 | Revue | Nouveau |
| `QUA-10` | Doit | Les versions de la distribution sont appliquées dans le délai fixé ; une version à support long existe | Audit | § 8 |
| `QUA-11` | Devrait | La brique déclare ses objectifs chiffrés de temps de réponse et de charge | Revue | Nouveau |
| `QUA-12` | Devrait | Les interfaces pour l'usager restent utilisables à faible débit, dans la limite de poids de page fixée | Test | Nouveau |
| `QUA-13` | Devrait | Toute démarche en ligne a un canal assisté : un agent public peut la réaliser au guichet pour l'usager, avec son accord tracé | Revue | Nouveau |
| `QUA-14` | Peut | Le suivi d'une démarche et ses notifications sont offerts par SMS ; les démarches simples, par USSD | Revue | Nouveau |

## 5. Déploiement et profils (`DEP-01` à `DEP-08`)

Une brique offre les mêmes interfaces dans les quatre profils ; seuls changent le lieu d'exécution et l'exploitant.

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| `DEP-01` | Doit | La spécification décrit le comportement de la brique dans chaque profil : Hébergé, Standard, Confidentiel, Périphérie | Revue | P 1 |
| `DEP-02` | Doit | Les interfaces sont identiques dans tous les profils | Test | P 1 |
| `DEP-03` | Doit | En profil Hébergé, les données de chaque administration sont cloisonnées dans les instances partagées | Test | § 6 |
| `DEP-04` | Doit | Un changement de profil n'oblige à refaire ni les agents ni la base de connaissance | Test | § 6 |
| `DEP-05` | Doit | La spécification déclare la variante embarquée de la brique, ou dit qu'elle n'en a pas | Test | § 8 |
| `DEP-06` | Doit | En profil Confidentiel, aucune donnée classifiée ne sort de l'installation ; les traces restent sur place, au format commun | Audit | § 6 |
| `DEP-07` | Doit | La brique s'installe par la distribution automatisée, sans opération manuelle non documentée | Test | § 9 |
| `DEP-08` | Doit | En profil Périphérie, le service est rendu hors connexion et se resynchronise sans perte | Test | § 8 |

> `DEP-05` et `DEP-08` supposent l'architecture embarquée (livrable `B12`, à rédiger). `DEP-06` est remplaçable par l'homologation propre au profil Confidentiel.

## Valeurs à fixer et réserves

| Exigence | Valeur manquante | Instance compétente | Décision A7 |
|---|---|---|---|
| `ARC-05` | Durée de maintien d'une version majeure dépréciée (12 mois arrêtés en `DA-05`) | Régulateur | `DA-05` |
| `SEC-04` | Autorité délivrant et révoquant les certificats des tiers | Régulateur, ANCy | `DA-23` |
| `SEC-05` | Paramètres de chiffrement en transit | ANCy | `DA-24` |
| `SEC-14` | Durée de conservation des journaux | Régulateur, IPDCP consultée | `DA-25` |
| `SEC-10`, `QUA-10` | Délais d'application des correctifs et versions par classe de service | ANCy, exploitants | `DA-26` |
| `QUA-03` | Intervalle des tests de restauration | Exploitants, comité | `DA-27` |
| `QUA-06`, `IA-05` | Format commun des traces (`OpenTelemetry` candidat) | Comité d'architecture | `DA-28` |
| `DAT-04` | Grille nationale de classification des données | Régulateur (ANCy, IPDCP consultées) | `DA-29` |

**Réserves légales :** les lois n° 2018-026 (cybersécurité) et n° 2019-014 (données personnelles) sont citées mais n'ont pas encore fait l'objet d'un rapprochement article par article avec l'ANCy, l'IPDCP et les juristes.
