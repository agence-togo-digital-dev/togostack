# Cadre et niveaux de conformité

État : `Projet` · Mise à jour : `18/12/2026`

## Niveaux de conformité proposés

La TOGOSTACK reprend les trois catégories d'évaluation de GovStack (déploiement, exigences et interfaces) auxquelles s'ajoute une quatrième catégorie pour le contrat natif IA, autour de deux niveaux de conformité :

| Niveau proposé | Critère proposé |
|---|---|
| Compatible | Seuil intermédiaire de couverture (50 % des exigences selon le modèle GovStack) |
| Conforme | Seuil complet (90 %) avec respect intégral des exigences de niveau `DOIT` et `NE DOIT PAS` |

## Vagues d'application sur l'existant

Tout système nouveau respecte l'ensemble des exigences obligatoires dès sa mise en service (`B4`, `DA-18`). Pour un système déjà en production, la mise en conformité suit une trajectoire encadrée par la politique de mise en conformité de l'existant (`EXI-04`), selon trois vagues comptées à partir de la date d'effet de l'acte de publication (`PRO-20`) :

| Vague | Délai après publication | Exigences rattachées par défaut |
|---|---|---|
| `V0` | Dès la publication | Exigences `SEC` (sauf `SEC-06` et `SEC-13`) et contrat natif IA (`IA-01` à `IA-13`, `AGT-01` à `AGT-14`) |
| `V1` | 12 mois après | Exigences `ARC`, `DAT`, `QUA`, ainsi que `SEC-06` et `SEC-13` |
| `V2` | 24 mois après | Exigences `DEP`, ainsi que `ARC-12`, `ARC-13`, `DAT-02`, `DAT-03`, `DAT-05`, `DAT-11`, `DAT-14`, `QUA-05` et `QUA-08` |

## Avis conformes, dérogations et indépendance

| Mécanisme | Règle de gouvernance | Références |
|---|---|---|
| Revue d'architecture | Tout nouveau projet numérique de l'ATD passe une revue d'architecture avant le lancement de son marché | `REF-09` |
| Avis conforme des administrations | Instruit par la cellule de conformité (distincte des équipes de projet) et signé par le régulateur | `GOV-03`, `GOV-09` |
| Projets portés par l'ATD | Même procédure, mêmes pièces et mêmes tests ; l'avis ou la dérogation est arrêté par le comité d'architecture sans vote des membres de l'ATD et publié avec ses motifs | `GOV-15`, `GOV-16`, `GOV-17` |
| Dérogation à une exigence | Autorisation écrite et limitée dans le temps montrant que le principe directeur dont découle l'exigence reste respecté par un autre moyen | `PRI-03` |
