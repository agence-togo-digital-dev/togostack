# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    SERVICE ||--o{ MODELE : detient
    MODELE ||--o{ MESSAGE : instancie
    PERSONNE ||--o{ MESSAGE : recoit
    PERSONNE ||--|| PREFERENCES : regle
    PERSONNE ||--o{ COORDONNEE : declare
    MESSAGE ||--|{ TENTATIVE : "achemine par"
    CANAL ||--o{ TENTATIVE : porte
    MESSAGE ||--o{ REPONSE : suscite
    MESSAGE ||--|| SUIVI : "laisse pour trace"
    MESSAGE ||--o| ELEMENT_DE_BOITE : "depose dans la boite"
    PERSONNE ||--|| BOITE : possede
    PERSONNE_MORALE ||--|| BOITE : possede
    BOITE ||--o{ ELEMENT_DE_BOITE : garde
    ELEMENT_DE_BOITE ||--o| PREUVE : "atteste par"
```

Le message appartient au système d'envoi et s'efface. L'élément de boîte en est la copie remise à l'usager, qui la garde.

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Modèle | Service émetteur | Oui |
| Message, tentative | Brique, système d'envoi | Contenu et coordonnées utilisées effacés après [durée] |
| Suivi de remise | Brique, système d'envoi | Oui, sans contenu ni coordonnée |
| Réponse de l'usager | Service émetteur | Non : transmise, puis effacée après [durée] |
| Préférences, coordonnées | Usager | Oui |
| Boîte de réception et ses éléments | Usager, ou personne morale | Oui, jusqu'à la suppression par l'usager |
| Preuve de notification | Brique | Oui, sans le document |
| Original de l'acte | Administration qui l'a délivré | Non |

## 7.3 Objets

Chaque objet est décrit par un JSON Schema, qui fait foi.

**Message**. Objet du système d'envoi, effacé après la durée fixée.

Schéma : `schemas/message.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_message` | chaîne | attribué par la brique | Identifiant, utilisé dans le suivi et les réponses |
| `id_demande` | chaîne | toujours | Identifiant unique de la demande d'envoi, qui permet d'ignorer un rejeu |
| `service` | chaîne | toujours | Service émetteur |
| `id_dossier` | chaîne | si le message concerne un dossier | Dossier d'origine |
| `destinataire` | objet | toujours | `type` (`personne`, `personne_morale`), `identifiant`, et `secteur` pour une personne |
| `telephone_service` | chaîne | si l'usager n'a pas de préférence connue | Numéro donné par l'usager au service émetteur et vérifié par lui |
| `modele` | chaîne | toujours | Modèle utilisé |
| `valeurs` | objet | toujours | Champs variables du modèle ; vide si aucun |
| `priorite` | chaîne | toujours | `prioritaire`, `normal`, `differe` |
| `valeur_de_preuve` | booléen | toujours | La mise à disposition et la première lecture sont horodatées |
| `documents` | liste | si un document ou un acte est remis | Documents déposés dans la boîte de réception, jamais joints à un SMS ou à un courriel : `nom`, `format`, `empreinte`, `niveau_minimum` |
| `agent_ia` | chaîne | si un agent IA est à l'origine du message | Identifiant de l'agent IA |
| `statut` | chaîne | attribué par la brique | `en_attente`, `envoye`, `remis`, `lu`, `echec` |

**Modèle**

Schéma : `schemas/modele.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_modele` | chaîne | toujours | Identifiant |
| `service` | chaîne | toujours | Service émetteur |
| `finalite` | chaîne | toujours | Raison de l'envoi |
| `indispensable` | booléen | toujours | Le message est nécessaire à la démarche ; l'usager ne peut pas le refuser |
| `textes` | liste | toujours | Une version par langue et par format : `langue`, `format` (`court`, `long`, `voix`), `texte` |
| `champs` | liste | toujours | Champs variables attendus ; vide si aucun |
| `approuve_par` | chaîne | si le modèle est en service | Personne qui a approuvé le modèle pour l'administration émettrice |
| `statut` | chaîne | toujours | `projet`, `en_service`, `retire` |

**Suivi de remise**. Il ne contient aucun autre champ.

Schéma : `schemas/suivi.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_message` | chaîne | toujours | Message concerné |
| `service` | chaîne | toujours | Service émetteur |
| `statut` | chaîne | toujours | `en_attente`, `envoye`, `remis`, `lu`, `echec` |
| `tentatives` | liste | toujours | Une ligne par canal essayé : `canal`, `horodatage`, `statut`, `motif` en cas d'échec |

**Élément de la boîte de réception**. Gardé jusqu'à ce que l'usager le supprime.

Schéma : `schemas/element-boite.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_message` | chaîne | toujours | Message d'origine |
| `emetteur` | chaîne | toujours | Administration qui a écrit |
| `objet` | chaîne | toujours | Objet, lisible dans la liste |
| `contenu` | chaîne | toujours | Texte du message |
| `documents` | liste | si un document a été remis | Documents et actes : `nom`, `format`, `empreinte`, `niveau_minimum` |
| `depose_le` | horodatage | toujours | Date et heure du dépôt |
| `lu_le` | horodatage | après lecture | Date et heure de la première lecture |
| `statut` | chaîne | toujours | `present`, `corbeille` |
| `efface_le` | date | si `corbeille` | Date à laquelle l'élément sera définitivement effacé |

**Preuve de notification**. Elle ne contient aucun autre champ.

Schéma : `schemas/preuve.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_message` | chaîne | toujours | Message concerné |
| `empreintes` | liste | toujours | Empreintes des documents remis, sans leur contenu |
| `mise_a_disposition` | objet | toujours | `horodatage` et `jeton` d'horodatage (RFC 3161) |
| `premiere_lecture` | objet | après lecture | `horodatage`, `jeton`, et `acr`, le niveau de garantie du lecteur |
| `remise_guichet` | horodatage | si le document a été retiré au guichet | Date et heure de la remise |

**Préférences**

Schéma : `schemas/preferences.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `canaux` | liste | toujours | Liste ordonnée parmi `sms`, `voix`, `courriel`, `messagerie`, `boite` |
| `langue` | chaîne | toujours | Code de langue (ISO 639) |
| `refus_non_indispensables` | booléen | toujours | L'usager refuse les messages non indispensables |
| `accord_preuve_en_ligne` | booléen | toujours | L'usager accepte de recevoir en ligne les notifications à valeur de preuve |
| `coordonnees` | liste | si l'usager en a déclaré | `type` (`telephone`, `courriel`, `messagerie`), `valeur`, `verifiee_le` |

**Réponse de l'usager**

Schéma : `schemas/reponse.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_reponse` | chaîne | toujours | Identifiant |
| `id_message` | chaîne | toujours | Message auquel l'usager répond |
| `id_dossier` | chaîne | si le message en portait un | Dossier d'origine |
| `canal` | chaîne | toujours | Canal de la réponse |
| `texte` | chaîne | toujours | Texte, ou transcription d'un message vocal |
| `demande_une_personne` | booléen | toujours | L'usager demande à parler à une personne |
| `horodatage` | horodatage | toujours | Date et heure de réception, en temps universel |
