# Implémentations sectorielles

## En bref

Les implémentations sectorielles adaptent le socle commun TOGOSTACK aux besoins propres d'un secteur sans réécrire le socle. Une extension sectorielle hérite de toutes les exigences transversales (`togostack-cfr` et `togostack-cfr-ia`) et ne peut jamais les affaiblir (`PRO-25`, `DA-13`).

Les secteurs **Santé** et **Agriculture** disposent chacun d'un espace dédié et indépendant (`health/` et `agriculture/`), permettant d'intégrer de futurs secteurs sans modifier les chemins existants.

## Cadre général

- [Principes d'extension sectorielle](extension-principles.md)
- [Cadre des espaces sectoriels](framework.md)
- [Gabarit d'extension sectorielle](template.md)
- [Interopérabilité intersectorielle](cross-sectoral-interoperability.md)

## Secteurs

| Ordre | Secteur | Identifiant | Statut |
|---|---|---|---|
| 1 | [Santé](health/README.md) | `togostack-ext-sante` | En préparation (`FHIR` arrêté, `DA-01`) |
| 2 | [Agriculture](agriculture/README.md) | `togostack-ext-agriculture` | `À venir` |
