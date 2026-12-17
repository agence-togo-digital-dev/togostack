# Implémentations sectorielles

> **Famille :** J du catalogue (`J1`–`J3`) · **Livrable associé :** `B13` (Espaces de données sectoriels) · **Disponibilité :** `Partielle` (cadre général et orientations Santé/Agriculture issus du Catalogue `v0.2` et `A7` ; extensions détaillées à venir)

## En bref

Les implémentations sectorielles adaptent le socle commun TOGOSTACK aux besoins propres d'un secteur sans réécrire le socle. Une extension sectorielle hérite de toutes les exigences transversales (`togostack-cfr` et `togostack-cfr-ia`) et ne peut jamais les affaiblir (`PRO-25`, `DA-13`).

Les secteurs **Santé** (`DA-21`) et **Agriculture** (`DA-38`) sont structurés au même niveau sous deux chemins indépendants (`health/` et `agriculture/`), permettant d'ajouter de futurs secteurs (`J3`) sans déplacer les pages existantes.

## Cadre général

- [Principes d'extension sectorielle](extension-principles.md)
- [Cadre des espaces sectoriels (B13 / Famille J)](framework.md)
- [Gabarit d'extension sectorielle (J1)](template.md)
- [Interopérabilité intersectorielle](cross-sectoral-interoperability.md)

## Secteurs ouverts (plan de travail à valider)

| Ordre (`J3`) | Secteur | Identifiant proposé | Décision A7 | Chemin indépendant | Disponibilité |
|---|---|---|---|---|---|
| 1 | **Santé** | `togostack-ext-sante` | `DA-01` (FHIR), `DA-21`, `DA-31` (ouverte) | [Santé (`health/`)](health/README.md) | `Partielle` |
| 2 | **Agriculture** | `togostack-ext-agriculture` | `DA-38` | [Agriculture (`agriculture/`)](agriculture/README.md) | `À venir` |
