# Projet de demande de modification (conforme à A4)

> **État :** Projet préparé pour revue (aucun tag, acte de publication, validation ni version officielle créé)

## 1. Demande de modification

| Rubrique | Contenu |
|---|---|
| Référence | `DM-togostack-global-0003` *(numéro proposé pour enregistrement par le secrétariat)* |
| Titre | Mise à jour des 13 briques validées (`TOGOSTACK-20261222T105013Z-1-001.zip`), publication du Socle commun `v0.2` et mise en commentaire du reste |
| Demandeur | Équipe éditoriale / Gouvernance digitale de l'ATD |
| Spécifications visées | `IDN` (`0.5`), `ECH` (`0.2`), `SIG` (`0.1`), `REG` (`0.2`), `DEM` (`0.2`), `PAI` (`0.1`), `NOT` (`0.2`), `ARC` (`0.1`), `CAT` (`0.1`), `LAC` (`0.1`), `DEC` (`0.1`), `ESP` (`0.1`), `CAG` (`0.1`), `Socle commun` (`0.2`), `Modèle de fiche` (`0.1`), `Catalogue` (`0.1`) |
| Éléments touchés | `docs/building-blocks/`, `docs/SUMMARY.md`, `gitbook-docs.yaml`, `scripts/`, `reports/`, `.gitignore` |
| Effet sur la navigation | Seules les 13 briques validées, le catalogue, le socle commun et le modèle de fiche restent exposés dans `docs/SUMMARY.md` et `gitbook-docs.yaml` ; le reste est commenté. |

## 2. Points restant à compléter

1. Joindre les schémas JSON et fichiers OpenAPI manquants pour `IDN` (`v0.5`), `ECH`, `REG`, `DEM` et `NOT` (`41` références).
2. Vérifier l'harmonisation de version entre `TOGOSTACK_Brique_Echange_de_donnees_Specification_v0.1.md` (nom de fichier `v0.1`, en-tête `0.2`) et `TOGOSTACK_Catalogue_des_briques_v0.1.md` (qui cite `Identité` en `0.4` alors que le zip contient `0.5`).
