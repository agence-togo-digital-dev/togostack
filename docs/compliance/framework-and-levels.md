# Cadre et niveaux de conformité (F1)

> **Livrables :** `F1` (Cadre de conformité), `F5` (Auto-évaluation), `F6` (Avis conforme), `F7` (Homologation sécurité), `F8` (Dérogations), `F11` (Existant) · **Disponibilité :** `Partielle`

## Niveaux et catégories proposés (`Catalogue v0.2`)

GovStack évalue trois catégories (déploiement, exigences, interfaces) à deux seuils (50 % et 90 %). Le catalogue `v0.2` propose d'ajouter une **quatrième catégorie pour le contrat natif IA** et de retenir deux niveaux :

| Niveau proposé | Critère proposé |
|---|---|
| **Compatible** | Seuil intermédiaire de couverture (modèle GovStack : 50 % des exigences) |
| **Conforme** | Seuil complet (90 %) avec **100 % des exigences classées `Doit` respectées** |

Les spécifications détaillées de `F1` (durée de validité, barèmes définitifs), `F5`, `F6`, `F7`, `F8` et `F11` restent **À venir**.

## Vagues d'application sur l'existant (`B4 § 1.2`, `DA-18`)

- **Nouveau système** : respecte toutes les exigences `Doit` dès sa mise en service.
- **Système déjà en production** : mise en conformité selon une trajectoire (`F11`, `EXI-04`) par vagues comptées depuis la date d'effet de l'acte de publication (`PRO-20`) :
  - **`V0`** : dès la publication (`SEC` hors `SEC-06`/`SEC-13`, et contrat natif IA `IA`/`AGT`).
  - **`V1`** : 12 mois après (`ARC`, `DAT`, `QUA`, plus `SEC-06` et `SEC-13`).
  - **`V2`** : 24 mois après (`DEP`, plus exceptions `ARC-12/13`, `DAT-02/03/05/11/14`, `QUA-05/08`).

## Avis conformes, dérogations et indépendance (`A2`)

- Pour tout projet d'une administration, l'avis conforme et les dérogations sont instruits par la cellule de conformité et signés par le régulateur (`GOV-03`, `GOV-09`).
- Pour un projet porté par l'ATD, l'avis ou la dérogation est arrêté collégialement par le comité d'architecture sans vote des membres de l'ATD et publié avec ses motifs (`GOV-15` à `GOV-17`).

![Procédures détaillées F1 à F11 à venir](assets/coming-soon.svg)
