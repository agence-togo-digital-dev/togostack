# Règles de rédaction d'une fiche de brique

> **Statut :** validé, version 1.0, 22 décembre 2026. Modèle applicable à l'ensemble des fiches de briques.

Toutes les fiches de la TOGOSTACK suivent le même plan et les mêmes conventions. Le plan reprend celui des fiches GovStack et lui ajoute ce que le contexte togolais exige.

## 1. Plan obligatoire

| Chapitre | Contenu | Origine |
|---|---|---|
| Page d'accueil | Statut, fiche d'identité de la brique, choix d'architecture | Ajout |
| 1. Historique des versions | Versions, circuit de validation | GovStack |
| 2. Description | Objet, acteurs et rôles, vue d'ensemble, dépendances, hors périmètre | GovStack, dépendances ajoutées |
| 3. Terminologie | Définitions | GovStack |
| 4. Fonctionnalités clés | Ce que la brique apporte, en langage métier | GovStack |
| 5. Exigences transversales | Renvoi au socle commun, puis exigences propres | GovStack |
| 6. Exigences fonctionnelles | Exigences numérotées, par acteur ; sections « agents IA » et « mode contraint » | GovStack, sections ajoutées |
| 7. Modèle de données | Diagramme des entités, tableaux de champs, schémas | GovStack |
| 8. API de service | Interfaces offertes et exigées | GovStack |
| 9. Flux internes | Parcours pas à pas | GovStack |
| 10. Gouvernance et admission | Qui opère, qui contrôle, comment on se raccorde | Ajout |
| 11. Points ouverts | Décisions arrêtées, points à vérifier, valeurs à fixer | Ajout |
| 12. Références | Standards, textes, documents liés | GovStack |

## 2. Sections qui ne peuvent pas être omises

| Section | Emplacement | Si la brique n'est pas concernée |
|---|---|---|
| Dépendances | Chapitre 2 | Écrire « aucune » |
| Usage par les agents IA | Chapitre 6 | Écrire « sans objet » et le justifier |
| Mode contraint | Chapitre 6 | Écrire « sans objet » et le justifier |
| Décisions arrêtées | Chapitre 11 | Toujours renseignée |

## 3. Conventions

**Exigences.** Une exigence tient en une phrase, se vérifie et porte un identifiant `CODE-DOMAINE-NN` et un niveau : OBLIGATOIRE, RECOMMANDÉ ou OPTIONNEL.

**Socle commun.** Une fiche ne répète pas une exigence du socle. Le chapitre 5 commence par la liste des domaines du socle applicables.

**Modèle de données.** Trois représentations, dans cet ordre :

1. un diagramme des entités et de leurs relations ;
2. un tableau qui indique où réside chaque entité ;
3. un tableau de champs par objet, doublé d'un JSON Schema qui fait foi.

**API.** Un fichier OpenAPI pour les interfaces propres à la brique. Une interface définie par un standard est citée, pas redécrite.

**Flux.** Des étapes numérotées, une action par étape, sans jargon.

**Nommage.** Règles SOC-NOM du socle commun.

**Neutralité.** Une fiche fixe un contrat. Elle peut citer des produits à titre d'exemple, jamais les imposer.

**Valeurs non fixées.** Elles figurent entre crochets `[ ]` et sont reprises au chapitre 11.

## 4. Ce qui ne figure pas dans une fiche

| Contenu | Où il figure |
|---|---|
| Étapes pratiques de raccordement, formulaires, contacts | Guide « Se connecter à la TOGOSTACK » |
| Règles communes à toutes les briques | Socle commun |
| Textes juridiques | Section « Gouvernance et textes » |

## 5. Arborescence d'une fiche

```
briques/<nom-de-la-brique>/
├── README.md
├── 1-historique-des-versions.md
├── …
├── 12-references.md
├── schemas/        JSON Schema, un fichier par objet
└── openapi/        fichier OpenAPI de la brique
```

## 6. Liste de contrôle avant publication

* Le plan compte les douze chapitres et la page d'accueil.
* Chaque exigence a un identifiant unique et un niveau.
* Aucune exigence du socle n'est répétée.
* Les sections « dépendances », « agents IA » et « mode contraint » sont renseignées.
* Le diagramme des entités est à jour avec les tableaux de champs.
* Les schémas et le fichier OpenAPI sont valides.
* Le chapitre 11 distingue ce qui est décidé, à vérifier et à fixer.
* Aucun produit n'est imposé.

## Gabarit vierge

Copier ce plan dans `briques/<nom-de-la-brique>/`, un fichier par chapitre. Les textes en italique sont des consignes à remplacer.

````markdown
# Brique <Nom>

> **Statut :** projet, version 0.1, <date>. Ne vaut pas spécification adoptée.

*Une phrase : ce que la brique permet, et à qui.*

## Fiche d'identité

| | |
|---|---|
| **Code** | *Trois lettres, par exemple `IDN`* |
| **Opérateur** | *Organisme qui exploite la brique* |
| **Autorités de contrôle** | *Organismes qui fixent les règles ou contrôlent* |
| **Version** | |
| **Dépend de** | *Autres briques et infrastructures* |
| **Utilisée par** | *Briques et services consommateurs* |

## Choix d'architecture

*Trois choix au plus, numérotés.*

---

# 1. Historique des versions

| Version | Date | Auteur | Nature des modifications |
|---|---|---|---|

## Circuit de validation prévu

| Étape | Acteur | Objet |
|---|---|---|

---

# 2. Description

## 2.1 Objet
## 2.2 Différence avec la brique GovStack correspondante
## 2.3 Acteurs et rôles
## 2.4 Vue d'ensemble
## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|

## 2.6 Hors périmètre

---

# 3. Terminologie

| Terme | Définition |
|---|---|

---

# 4. Fonctionnalités clés

*Une sous-section par fonctionnalité, en langage métier.*

---

# 5. Exigences transversales

## 5.1 Exigences du socle commun applicables

| Domaine du socle | Applicable | Précision |
|---|---|---|

## 5.2 Exigences propres à la brique

| Id | Exigence | Niveau |
|---|---|---|
| `XXX-EXT-01` | | |

---

# 6. Exigences fonctionnelles

*Une sous-section par acteur ou par fonction.*

| Id | Exigence | Niveau |
|---|---|---|
| `XXX-DOM-01` | | |

## 6.x Usage par les agents IA

*Obligatoire. Comment un agent ou un serveur MCP utilise la brique, avec quelles limites.*

## 6.y Mode contraint

*Obligatoire. Fonctionnement en faible débit et hors ligne.*

---

# 7. Modèle de données

## 7.1 Diagramme des entités
## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|

## 7.3 Objets

*Un tableau de champs par objet, avec le lien vers son JSON Schema.*

| Champ | Type | Présence | Description |
|---|---|---|---|

---

# 8. API de service

## 8.1 Interfaces offertes
## 8.2 Interfaces exigées
## 8.3 Codes d'erreur

---

# 9. Flux internes

*Un flux par parcours, en étapes numérotées.*

---

# 10. Gouvernance et admission

## 10.1 Répartition des responsabilités
## 10.2 Raccordement
## 10.3 Suspension et retrait
## 10.4 Ancrage juridique

---

# 11. Points ouverts

## 11.1 Décisions arrêtées

| Sujet | Décision | Date |
|---|---|---|

## 11.2 Points à vérifier sur l'existant

| Point | Auprès de | Chapitres concernés |
|---|---|---|

## 11.3 Valeurs à fixer

| Valeur | Par |
|---|---|

---

# 12. Références

## 12.1 Standards
## 12.2 Cadres de référence
## 12.3 Documents liés
````
