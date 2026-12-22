# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    TENEUR ||--o{ REGISTRE : tient
    REGISTRE ||--|{ CHAMP : decrit
    REGISTRE ||--o{ QUESTION : offre
    REGISTRE ||--o{ ENREGISTREMENT : contient
    REGISTRE ||--o{ DROIT_D_ACCES : ouvre
    CONSOMMATEUR ||--o{ DROIT_D_ACCES : recoit
    CONVENTION ||--o{ DROIT_D_ACCES : fonde
    DROIT_D_ACCES |o--o{ CONSULTATION : autorise
    REGISTRE ||--o{ CONSULTATION : trace
    ENREGISTREMENT ||--o{ MODIFICATION : historise
    ENREGISTREMENT ||--o{ EVENEMENT : declenche
    ENREGISTREMENT ||--o{ RECTIFICATION : "vise par"
    ENREGISTREMENT ||--o{ REFERENCE : "designe par"
    CONSOMMATEUR ||--o{ REFERENCE : recoit
    ENREGISTREMENT ||--o{ ATTESTATION : "etablit (facultatif)"
    REFERENTIEL ||--o{ CODE : contient
    ENREGISTREMENT }o--o{ CODE : utilise
```

| Relation | Sens |
|---|---|
| Registre, champ, question | Un registre publie ses champs et ses questions, sans aucune valeur |
| Registre, droit d'accès, consommateur | Un droit relie un consommateur à un registre, pour une finalité et des niveaux donnés |
| Droit d'accès, consultation | Chaque demande est faite au titre d'un droit et laisse une trace |
| Enregistrement, référence, consommateur | Un enregistrement de personne a une référence différente pour chaque consommateur |
| Enregistrement, attestation | Un enregistrement peut donner lieu à des attestations, si le registre en délivre |

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Fiche de registre (champs, questions) | Teneur | Oui, liste des registres de référence |
| Enregistrement, modification | Teneur | Non |
| Droit d'accès, référence | Teneur | Non |
| Consultation, événement, rectification | Teneur | Non |
| Attestation | Personne concernée, dans son portefeuille ; la liste d'états chez le teneur | Non |
| Référentiel, code | Teneur du référentiel | Oui, publication commune |

## 7.3 Objets

Chaque objet est décrit par un JSON Schema, qui fait foi.

**Fiche de registre**

Schéma : `schemas/fiche-registre.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_registre` | chaîne | toujours | Identifiant du registre |
| `nom` | chaîne | toujours | Nom du registre |
| `teneur` | chaîne | toujours | Code de l'administration qui tient le registre |
| `objet` | chaîne | toujours | Catégorie de données : `personne`, `organisme`, `lieu`, `bien`, `acte` |
| `secteur` | chaîne | toujours | Secteur de rattachement |
| `texte_fondateur` | chaîne | toujours | Référence du texte de désignation |
| `donnees_personnelles` | booléen | toujours | Le registre contient des données personnelles |
| `niveaux` | liste | toujours | Niveaux de réponse offerts : `existence`, `verification`, `question`, `champs`, `complet` |
| `champs` | liste | toujours | Champs du registre : `nom`, `libelle`, `type`, `referentiel`, `classification`, `donnee_personnelle`, `reserve_teneur` |
| `questions` | liste | si le niveau `question` est offert | Questions calculées : `code`, `libelle`, `parametres`, `champs_utilises` |
| `criteres_recherche` | liste | si la recherche de personne est offerte | Champs exigés dans toute recherche |
| `services` | liste | toujours | Services exposés sur le RSIA |
| `evenements` | liste | si le registre publie des événements | Types d'événements publiés |
| `attestations` | liste | si le registre délivre des attestations | Types d'attestation : `code`, `libelle`, `vct`, `champs`, `questions`, `duree_validite`, `delai_etat`, `metadonnees` |
| `version` | chaîne | toujours | Version de la fiche |
| `statut` | chaîne | toujours | `test`, `production`, `suspendu`, `retire` |

**Droit d'accès à un registre**

Schéma : `schemas/droit-acces.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_droit` | chaîne | toujours | Identifiant du droit |
| `registre` | chaîne | toujours | Identifiant du registre |
| `consommateur` | chaîne | toujours | Sous-système du RSIA qui reçoit le droit |
| `convention` | chaîne | toujours | Référence de la convention |
| `finalite` | chaîne | toujours | Finalité autorisée |
| `niveaux` | liste | toujours | Niveaux autorisés |
| `questions` | liste | si le niveau `question` est ouvert | Codes des questions autorisées |
| `champs` | liste | si le niveau `champs` est ouvert | Champs autorisés |
| `texte` | chaîne | si le niveau `complet` est ouvert à un autre service que le teneur | Texte qui autorise ce service à lire le dossier complet |
| `recherche` | booléen | toujours | Recherche d'une personne autorisée |
| `agents_ia` | liste | toujours | Niveaux ouverts aux agents IA ; vide si aucun |
| `accord_requis` | booléen | toujours | Accord de la personne exigé à chaque demande |
| `plafond_jour` | entier | toujours | Nombre maximal de demandes par jour |
| `debut` | date | toujours | Début de validité |
| `fin` | date | toujours | Fin de validité |
| `statut` | chaîne | toujours | `actif`, `suspendu`, `retire`, `expire` |

**Demande à un registre**. Commune aux niveaux `existence`, `verification`, `question` et `champs`.

Schéma : `schemas/demande.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_demande` | chaîne | toujours | Identifiant unique, qui permet d'ignorer un rejeu |
| `id_droit` | chaîne | toujours | Droit d'accès utilisé |
| `niveau` | chaîne | toujours | `existence`, `verification`, `question` ou `champs` ; égal à celui du point d'accès appelé |
| `designation` | objet | toujours | Ce qui désigne l'enregistrement : `type` (`identifiant_derive`, `reference`, `identifiant`), `valeur`, et `secteur` pour un identifiant dérivé |
| `finalite` | chaîne | toujours | Finalité, conforme au droit d'accès |
| `valeurs` | objet | au niveau `verification` | Valeurs à comparer, par champ |
| `question` | objet | au niveau `question` | `code` et `parametres` de la question |
| `champs` | liste | au niveau `champs` | Champs demandés |
| `date_valeur` | date | si elle diffère du jour | Date à laquelle la donnée est demandée |
| `reference_accord` | chaîne | si le droit l'exige | Référence de l'accord recueilli auprès de la personne |

**Réponse d'un registre**. Elle contient un seul des quatre résultats, celui du niveau demandé.

Schéma : `schemas/reponse.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_demande` | chaîne | toujours | Identifiant de la demande |
| `registre` | chaîne | toujours | Identifiant du registre |
| `niveau` | chaîne | toujours | Niveau de la réponse, égal à celui de la demande |
| `date_valeur` | date | toujours | Date à laquelle la donnée est valable |
| `horodatage` | horodatage | toujours | Date et heure de la réponse, en temps universel |
| `existe` | booléen | au niveau `existence` | Un enregistrement actif existe à cette date |
| `comparaisons` | objet | au niveau `verification` | `correspond` ou `ne_correspond_pas`, par champ |
| `resultat` | chaîne | au niveau `question` | `oui`, `non`, `indetermine` |
| `champs` | objet | au niveau `champs` | Champs demandés et leur valeur |
| `reference` | chaîne | si le consommateur est abonné ou doit revenir sur le dossier | Référence propre au consommateur |

**Demande de recherche d'une personne**

Schéma : `schemas/recherche-demande.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_demande` | chaîne | toujours | Identifiant unique |
| `id_droit` | chaîne | toujours | Droit d'accès utilisé |
| `finalite` | chaîne | toujours | Finalité, conforme au droit d'accès |
| `criteres` | objet | toujours | Valeurs déclarées, pour tous les champs de `criteres_recherche` |
| `agent_public` | chaîne | toujours | Agent public qui effectue la recherche |

**Réponse à une recherche de personne**. Elle ne contient aucun autre champ.

Schéma : `schemas/recherche-reponse.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_demande` | chaîne | toujours | Identifiant de la demande |
| `resultat` | chaîne | toujours | `aucune`, `unique`, `multiple` |
| `reference` | chaîne | si `unique` | Référence propre au consommateur |

**Événement**. Il ne contient aucun autre champ.

Schéma : `schemas/evenement.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_evenement` | chaîne | toujours | Identifiant, utilisé pour l'accusé de réception |
| `registre` | chaîne | toujours | Identifiant du registre |
| `type` | chaîne | toujours | `creation`, `modification`, `suspension`, `cloture`, `annulation` |
| `reference` | chaîne | toujours | Référence propre à l'abonné pour une personne ; identifiant de l'enregistrement dans les autres cas |
| `date_effet` | date | toujours | Date d'effet |
| `horodatage` | horodatage | toujours | Date et heure d'envoi, en temps universel |

**Consultation**

Schéma : `schemas/consultation.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `horodatage` | horodatage | toujours | Date et heure, en temps universel |
| `id_demande` | chaîne | toujours | Demande concernée |
| `consommateur` | chaîne | toujours | Sous-système qui a interrogé le registre |
| `id_droit` | chaîne | sauf lecture par le teneur ou la personne concernée, ou refus faute de droit | Droit d'accès utilisé |
| `finalite` | chaîne | si la demande en cite une | Finalité déclarée |
| `operation` | chaîne | toujours | `existence`, `verification`, `question`, `champs`, `complet`, `recherche` |
| `objet_demande` | liste | selon l'opération | Codes des champs ou de la question demandés, sans valeur |
| `id_enregistrement` | chaîne | si un enregistrement est trouvé | Enregistrement concerné |
| `acteur` | objet | si un agent public ou un agent IA agit | `type` (`agent_public`, `agent_ia`), `identifiant`, et `tache` pour un agent IA sans usager |
| `visible_personne` | booléen | toujours | Consultation montrée à la personne concernée |
| `resultat` | chaîne | toujours | `succes`, `refus`, `echec` |
| `motif` | chaîne | en cas de refus ou d'échec | Code d'erreur |

**Demande de rectification**

Schéma : `schemas/rectification.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_rectification` | chaîne | attribué par le registre | Identifiant de la demande |
| `registre` | chaîne | toujours | Identifiant du registre |
| `origine` | chaîne | toujours | `personne` ou `consommateur` |
| `reference` | chaîne | si l'origine est `consommateur` | Enregistrement concerné ; pour une personne, il est déduit de son authentification |
| `champ` | chaîne | toujours | Champ à corriger |
| `motif` | chaîne | toujours | Erreur constatée |
| `pieces` | liste | si nécessaire | Références des pièces justificatives |
| `prepare_par` | chaîne | si un agent IA l'a préparée | Identifiant de l'agent IA |
| `confirme_par` | chaîne | si un agent IA l'a préparée | Personne ou agent public qui a confirmé la demande avant son envoi |
| `statut` | chaîne | attribué par le registre | `deposee`, `en_instruction`, `acceptee`, `refusee` |
| `reponse` | chaîne | après instruction | Réponse motivée du teneur |

**Code de référentiel**

Schéma : `schemas/code-referentiel.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `code` | chaîne | toujours | Code |
| `libelle` | chaîne | toujours | Libellé en français |
| `parent` | chaîne | si le référentiel a plusieurs niveaux | Code du niveau supérieur |
| `debut` | date | toujours | Date de début |
| `fin` | date | si retiré | Date de fin |
| `remplace_par` | liste | si retiré et remplacé | Codes de remplacement |
| `contour` | objet | pour un territoire, si disponible | Contour au format GeoJSON (RFC 7946) |
