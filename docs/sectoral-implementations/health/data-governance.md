# Gouvernance des données — Santé

> **Identifiant :** `togostack-ext-sante` · **Disponibilité :** `Partielle`

## Règles de gouvernance consignées (`Catalogue v0.2`, `B2`)

- **Écart assumé sur la propriété de copie** : la formation sanitaire reste l'auteur de ce qu'elle verse ; le dépôt central en tient la copie de référence partagée. Ce choix est signalé dans le Catalogue `v0.2` comme un écart assumé au principe `P2` (« le producteur reste propriétaire »).
- **Point à instruire (`B2 § 1`)** : un dépôt de santé partagé exige de préciser formellement qui produit, conserve, rectifie et diffuse chaque information ; le seul choix du format `FHIR` ne suffit pas à attribuer ces responsabilités.
- **Trois régimes d'accès** :
  1. **Référentiels** (annuaires, terminologies) : accès large à tout acteur certifié.
  2. **Services partagés** (dossier de santé partagé) : accès strict à un professionnel identifié, avec accord du patient.
  3. **Données pour l'analyse** (données pseudonymisées) : accès très strict, traitement dans l'espace sans extraction.

Les politiques détaillées de gouvernance sectorielle restent **À venir**.

![Spécification détaillée en préparation](assets/coming-soon.svg)

[Retour à l'extension Santé](README.md)
