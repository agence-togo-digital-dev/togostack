# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    MEMBRE ||--o{ SOUS_SYSTEME : declare
    SOUS_SYSTEME ||--o{ SERVICE : expose
    SERVICE ||--o{ VERSION : comporte
    SERVICE ||--|| FICHE_DE_SERVICE : "decrit par"
    SERVICE ||--o{ DROIT_D_ACCES : ouvre
    SOUS_SYSTEME ||--o{ DROIT_D_ACCES : recoit
    MEMBRE ||--o{ CONVENTION : signe
    CONVENTION ||--o{ DROIT_D_ACCES : fonde
    DROIT_D_ACCES ||--o{ ABONNEMENT : autorise
    SERVICE ||--o{ EVENEMENT : publie
    ABONNEMENT ||--o{ EVENEMENT : declenche
    SECTEUR ||--o{ SOUS_SYSTEME : rattache
    SERVICE ||--o{ ENTREE_DE_JOURNAL : trace
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Membre, sous-système | Cellule RSIA | Oui, composants centraux |
| Service, version, fiche | Membre fournisseur | Copie au catalogue |
| Convention | Les deux parties | Référence et empreinte seulement |
| Droit d'accès | Membre fournisseur | Sur son serveur de sécurité |
| Abonnement, événement | Membre fournisseur | Non : aucun composant central ne les reçoit |
| Secteur | ATD, par la brique Registres et référentiels | Non : lu dans la nomenclature |
| Entrée de journal | Chaque partie | Non |

## 7.3 Objets

Chaque objet est décrit par un JSON Schema, qui fait foi.

**Fiche de service**. Elle reprend la fiche type du dossier RSIA (document 08), complétée.

Schéma : `schemas/service.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_service` | chaîne | toujours | Identifiant du service |
| `membre` | chaîne | toujours | Membre fournisseur |
| `sous_systeme` | chaîne | toujours | Sous-système qui expose le service |
| `description` | chaîne | toujours | Objet du service |
| `donnees_personnelles` | booléen | toujours | Le service porte-t-il sur des personnes |
| `designation` | chaîne | si le service porte sur des personnes | Manière de désigner la personne : `identifiant_derive`, `reference` (propre au consommateur), `niu` |
| `secteur` | chaîne | si le service porte sur des personnes | Secteur du fournisseur, dans la nomenclature de l'ATD |
| `ouvert_a` | liste | toujours | Qui peut demander une convention : `administrations`, `acteurs_prives` |
| `cercles` | liste | si ouvert aux acteurs privés | Cercles d'acteurs privés admis |
| `conditions_acces` | chaîne | toujours | Ce que le demandeur doit justifier pour obtenir une convention : base légale, finalités admises |
| `reponse_oui_non` | booléen | toujours | Le service sait répondre par oui ou non |
| `evenements` | liste | toujours | Événements publiés : `type`, `description` ; vide si aucun |
| `disponibilite` | nombre | toujours | Disponibilité cible, en pourcentage |
| `adresse_etat` | adresse | toujours | Adresse qui indique si le service fonctionne |
| `openapi` | adresse | toujours | Description de l'interface |
| `version` | chaîne | toujours | Version du service |
| `statut` | chaîne | toujours | `active`, `depreciee`, `retiree` |
| `retrait_le` | date | si `depreciee` ou `retiree` | Date de retrait |

**Référence de convention**. Le texte signé reste chez les deux parties.

Schéma : `schemas/convention.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_convention` | chaîne | toujours | Identifiant, cité par les droits d'accès |
| `fournisseur` | chaîne | toujours | Membre fournisseur |
| `consommateur` | chaîne | toujours | Membre consommateur |
| `services` | liste | toujours | Une ligne par service couvert : `service`, `sous_systemes` consommateurs, `finalite`, `operations`, `evenements`, `plafond_jour` |
| `donnees_personnelles` | booléen | toujours | La convention porte sur des données personnelles |
| `base_legale` | chaîne | si données personnelles | Texte qui fonde l'échange |
| `secteurs` | objet | si données personnelles | Secteur du `fournisseur` et du `consommateur` |
| `niu` | booléen | toujours | Le NIU est transmis (IDN-EXT-13) |
| `agents_ia` | booléen | toujours | Des agents IA peuvent utiliser l'accès |
| `transmise_ipdcp_le` | date | si données personnelles, avant l'entrée en vigueur | Date de transmission à l'IPDCP |
| `empreinte` | chaîne | dès la signature | Empreinte du texte signé, qui reste chez les deux parties |
| `debut` | date | toujours | Entrée en vigueur |
| `fin` | date | toujours | Fin de validité |
| `statut` | chaîne | toujours | `projet`, `en_vigueur`, `suspendue`, `resiliee`, `expiree` |

**Droit d'accès à un service**. Un registre utilise l'objet plus précis de la fiche Registres et référentiels, qui ajoute les niveaux de réponse.

Schéma : `schemas/droit-acces.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_droit` | chaîne | toujours | Identifiant du droit |
| `convention` | chaîne | toujours | Convention qui fonde le droit |
| `service` | chaîne | toujours | Service ouvert |
| `consommateur` | chaîne | toujours | Sous-système qui reçoit le droit |
| `finalite` | chaîne | toujours | Finalité autorisée |
| `operations` | liste | toujours | Opérations autorisées |
| `evenements` | liste | toujours | Types d'événements autorisés ; vide si aucun |
| `agents_ia` | booléen | toujours | Des agents IA peuvent utiliser le droit |
| `plafond_jour` | entier | si la convention en fixe un | Nombre maximal de demandes par jour |
| `debut` | date | toujours | Début de validité |
| `fin` | date | toujours | Fin de validité, au plus tard celle de la convention |
| `statut` | chaîne | toujours | `actif`, `suspendu`, `retire`, `expire` |

**Abonnement**

Schéma : `schemas/abonnement.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id` | chaîne | attribué par le fournisseur | Identifiant de l'abonnement |
| `id_droit` | chaîne | toujours | Droit d'accès qui autorise l'abonnement |
| `abonne` | chaîne | attribué par le fournisseur | Sous-système abonné, déduit de l'appel |
| `portee` | chaîne | si différente de `references` | `references` (valeur par défaut) : les objets indiqués ; `tous` : tous les objets, si la convention le prévoit |
| `references` | liste | si la portée est `references` | Références connues de l'abonné |
| `types` | liste | si l'abonné ne veut pas tous les types autorisés | Types d'événements demandés |
| `fin` | date | attribué par le fournisseur | Fin de l'abonnement, qui est celle du droit d'accès |
| `statut` | chaîne | attribué par le fournisseur | `actif`, `suspendu`, `clos` |

**Événement**. Il ne contient aucun autre champ. Les événements de la fiche Registres et référentiels sont conformes à cet objet.

Schéma : `schemas/evenement.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_evenement` | chaîne | toujours | Identifiant, identique à chaque nouvelle présentation |
| `service` | chaîne | si la source n'est pas un registre | Service qui publie l'événement |
| `registre` | chaîne | si la source est un registre | Registre qui publie l'événement |
| `type` | chaîne | toujours | Type d'événement, parmi ceux de la fiche de service |
| `reference` | chaîne | toujours | Référence propre à l'abonné pour une personne ; identifiant de l'objet dans les autres cas |
| `date_effet` | date | toujours | Date d'effet |
| `horodatage` | horodatage | toujours | Date et heure d'envoi, en temps universel |
