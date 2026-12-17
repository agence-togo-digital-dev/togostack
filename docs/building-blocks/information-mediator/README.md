# Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Groupe :** Interopérabilité et échanges · **Version source :** `v0.1.0` (`0.1.0`) · **État A3 :** `Projet` (soumis à revue le 12 décembre 2026 ; non validé) · **Disponibilité :** `Documentée` (répartition des 10 sections sources sur les 13 chapitres B4)

## En bref

Le Médiateur d'échange permet aux applications et aux briques de différents organismes de communiquer par des interfaces publiées, sous contrôle des participants et avec des preuves d'échange. Il fournit un mécanisme commun de transport, d'adressage, de découverte, d'autorisation technique, de journalisation et de supervision. Il peut également assurer la distribution asynchrone d'événements.

| Rubrique | Valeur |
|---|---|
| Identifiant | `togostack-bb-mediateur` |
| Version source | `v0.1.0` |
| État selon A3 | `Projet` |
| Classe de service proposée | `Critique` (à confirmer) |
| Référentiels hérités | `togostack-cfr` (et `togostack-cfr-ia` selon § 5 / § 8.6) |
| Équivalent GovStack | [Information Mediator](https://specs.govstack.global/information-mediator) (alignement `1.1.1` et extensions nationales) |
| Implémentation de référence (informative) | `RSIA` (modèle X-Road et PKI nationale) |

## Correspondance des 10 sections sources vers le plan B4 à 13 chapitres

La source `C_Mediateur_echange_v0.1.0.docx` comporte dix chapitres. Conformément aux consignes d'alignement, l'ensemble du contenu source a été réparti sans perte ni invention sur les treize chapitres B4 :

| Chapitre B4 | Section source correspondante | Disponibilité |
|---|---|---|
| [01. Description](01-description.md) | `§ 2 Description` (`2.1` à `2.5`) + préambule | `Documentée` |
| [02. Historique des versions](02-version-history.md) | `§ 1 Historique des versions` | `Documentée` |
| [03. Terminologie](03-terminology.md) | `§ 3 Terminologie` | `Documentée` |
| [04. Fonctions clés](04-key-functionalities.md) | `§ 4 Fonctions numériques clés` (`KF-01`–`KF-06`) | `Documentée` |
| [05. Exigences fonctionnelles](05-functional-requirements.md) | `§ 6 Exigences fonctionnelles` (`FR-01`–`FR-40`) | `Documentée` |
| [06. Interfaces de service](06-service-apis.md) | `§ 8.1` à `§ 8.5` (hors `8.6`) | `Documentée` |
| [07. Interfaces pour les agents IA](07-agent-interfaces.md) | `§ 8.6 Interface pour les agents (extension nationale)` | `Partielle` (décision MCP ouverte) |
| [08. Exigences transversales spécifiques](08-cross-cutting-requirements.md) | `§ 5 Exigences transversales` (`CR-01`–`CR-06`) | `Documentée` |
| [09. Structures de données](09-data-structures.md) | `§ 7 Structures de données` | `Documentée` |
| [10. Enchaînements](10-workflows.md) | `§ 9.1` à `§ 9.3` (+ schémas extraits) | `Documentée` |
| [11. Variantes par profil de déploiement](11-deployment-profiles.md) | `§ 9.4 Variantes de déploiement (extension nationale)` | `Documentée` |
| [12. Implémentation de référence](12-reference-implementation.md) | `§ 10.1 Implémentation de référence (informative)` | `Partielle` (couverture RSIA à vérifier) |
| [13. Tests et ressources](13-tests-and-resources.md) | `§ 10.2` à `§ 10.5` (`T-01`–`T-18`, alignement, points ouverts, sources) | `Documentée` |
