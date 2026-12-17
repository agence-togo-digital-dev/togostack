# Architecture des données (B10, B13)

> **Livrables :** `B10` (Modèle commun de données et de connaissance) et `B13` (Espaces de données sectoriels) · **Version source :** `Non renseignée` · **État A3 :** `Non renseigné` · **Disponibilité :** `Partielle` (principes et exigences attestés dans A1, B1, B5 et Catalogue ; spécifications détaillées B10 et B13 à venir)

## En bref

Chaque donnée de la TOGOSTACK a un propriétaire désigné (`DAT-01`), un seul système maître (`DAT-06`) et un classement selon la grille nationale (`DAT-04`). Les données personnelles et les données classées sensibles sont hébergées au Togo sauf dérogation écrite (`DAT-12`), et aucun agent IA ne s'appuie sur une donnée dont la source, la date et le niveau de classification ne sont pas tracés (`IA-06`).

## Quatre briques et une base de connaissance pour les données

D'après le Catalogue des livrables (`v0.2`) :
- [Catalogue et gouvernance des données](../building-blocks/data-catalog/README.md) (`togostack-bb-catalogue`) : inventorie les données existantes, leurs propriétaires et leur classement.
- [Lac et produits de données](../building-blocks/data-platform/README.md) (`togostack-bb-donnees`) : collecte les données des domaines et publie les produits de données (`DAT-05`).
- [Registres et référentiels](../building-blocks/digital-registries/README.md) (`togostack-bb-referentiels`) : expose les données de référence faisant autorité (personnes, entreprises, territoires, nomenclatures ; `DAT-07`, `DAT-16`).
- [Décisionnel et tableaux de bord](../building-blocks/business-intelligence/README.md) (`togostack-bb-decisionnel`) : calcule et affiche les indicateurs (fusion avec le lac proposée dans `DA-19`).
- [Base de connaissance fédérée](../building-blocks/knowledge-base/README.md) (`togostack-bb-connaissance`) : indexe les contenus validés par les responsables données (`DAT-02`, `DAT-03`, `DAT-11`, `DAT-14`).

## Modèle commun de données et de connaissance (`B10`) — À venir

![Spécification en préparation](assets/coming-soon.svg)

La spécification détaillée `B10` (fiche de métadonnées commune, taxonomie nationale et grille de classification) est **À venir**. La définition de la grille nationale de classification des données fait l'objet de la décision ouverte **`DA-29`** (3 ou 4 niveaux, portée par le régulateur avec l'ANCy et l'IPDCP consultées).

## Espaces de données sectoriels (`B13`) — À venir

Un espace sectoriel est un environnement sécurisé porté par un ministère chef de file, assemblant les briques du socle (en profil Standard ou Confidentiel) pour trois types de contenus :

| Contenu | Exemple en santé (`DA-01`, `DA-21`) | Régime d'accès |
|---|---|---|
| Référentiels | Annuaires des professionnels et établissements, terminologies | Large : tout acteur certifié |
| Services partagés | Dossier de santé partagé | Strict : professionnel identifié, avec accord du patient |
| Données pour l'analyse | Données pseudonymisées pour pilotage et recherche | Très strict : traitement dans l'espace, sans extraction |

Voir la rubrique [Implémentations sectorielles](../sectoral-implementations/README.md) et les [Exigences transversales DAT-01 à DAT-16](cross-cutting-requirements.md).
