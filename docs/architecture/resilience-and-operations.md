# Résilience et exploitation (B9)

> **Livrable :** `B9` (Résilience, exploitation et support) · **Version source :** `Non renseignée` · **État A3 :** `Non renseigné` · **Disponibilité :** `Partielle` (exigences `QUA` et politique de reprise B1 disponibles ; spécification détaillée B9 à venir)

## En bref

Une panne du niveau central doit ralentir une administration sans l'arrêter (`QUA-05`, principe `P7`). Chaque brique déclare sa **classe de service** (`QUA-01`), publie son état de santé, ses mesures et ses traces au format commun (`QUA-06`) et s'installe par la distribution automatisée (`DEP-07`).

## Classes de service et continuité

Les exigences transversales [QUA-01 à QUA-14](cross-cutting-requirements.md#4-qualite-resilience-et-exploitation-qua-01-a-qua-14) posent trois classes de service :
- **Critique** : redondance et bascule testée obligatoires (`QUA-02`) — par exemple `togostack-bb-identite` (`CFR-01`) et `togostack-bb-mediateur` (à confirmer).
- **Importante** et **Standard** : niveaux de reprise, délais de correctifs (`SEC-10`) et sauvegardes adaptés.

## Politique de reprise en cas de coupure (`B1 § 5`)

1. Avant toute coupure, distinguer les actions locales réalisables de celles qui nécessitent une donnée fraîche ou une validation distante.
2. Si le service ne peut plus établir les droits, suspendre l'action protégée ; le mode dégradé ne crée aucun droit supplémentaire.
3. Au retour du réseau, rapprocher les références, rejouer les opérations admissibles sans double effet et isoler les conflits pour traitement humain.

## Spécification détaillée B9 — À venir

![Spécification en préparation](assets/coming-soon.svg)

La spécification détaillée `B9` (objectifs chiffrés de disponibilité, RTO/RPO, sauvegardes, supervision, support) reste **À venir**. Plusieurs paramètres font l'objet de décisions ouvertes dans [A7](../overview/architecture-decisions.md) :
- `DA-25` : durée de conservation des journaux (`SEC-14`) ;
- `DA-26` : délais d'application des correctifs de sécurité et versions (`SEC-10`, `QUA-10`) ;
- `DA-27` : intervalle des tests de restauration hors site (`QUA-03`) ;
- `DA-28` : format commun des traces (`OpenTelemetry` candidat pour `QUA-06`, `IA-05`).
