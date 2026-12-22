# Projet de demande de modification (conforme à A4)

> **État :** Projet préparé pour revue (aucun tag, acte de publication, validation ni version officielle créé)

## 1. Demande de modification

| Rubrique | Contenu |
|---|---|
| Référence | `DM-togostack-global-0003` *(numéro proposé pour enregistrement par le secrétariat)* |
| Titre | Passage en V1 (`1.0.0` / `1.0`) des rubriques `01`, `02`, `03` (13 briques validées) et `04`, avec maintien en commentaire de `05`–`08` et des 11 autres briques |
| Demandeur | Équipe éditoriale / Gouvernance digitale de l'ATD |
| Spécifications visées | Documents `01` (`overview/`), `02` (`architecture/`), `04` (`ai-native/`) en `1.0.0` (`Publiée`), et `13` briques validées (`IDN`, `ECH`, `SIG`, `REG`, `DEM`, `PAI`, `NOT`, `ARC`, `CAT`, `LAC`, `DEC`, `ESP`, `CAG`), `Socle commun`, `Modèle de fiche`, `Catalogue` en `1.0` (`Validée`) |
| Éléments touchés | `docs/SUMMARY.md`, `docs/README.md`, `docs/overview/`, `docs/architecture/`, `docs/building-blocks/`, `docs/ai-native/`, `gitbook-docs.yaml`, `scripts/`, `reports/` |
| Effet sur la navigation | `01`, `02`, `03` (13 briques validées + transversaux) et `04` sont actifs ; les 11 briques non validées et `05`–`08` sont commentés. |

## 2. Points restant à compléter

1. Joindre les schémas JSON et fichiers OpenAPI manquants pour `IDN` (`v0.5`), `ECH`, `REG`, `DEM` et `NOT` (`41` références).
2. Vérifier l'harmonisation de version entre `TOGOSTACK_Brique_Echange_de_donnees_Specification_v0.1.md` (nom de fichier `v0.1`, en-tête `0.2`) et `TOGOSTACK_Catalogue_des_briques_v0.1.md` (qui cite `Identité` en `0.4` alors que le zip contient `0.5`).
