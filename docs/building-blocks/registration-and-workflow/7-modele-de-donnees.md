# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    ADMINISTRATION ||--o{ DEMARCHE : offre
    DEMARCHE ||--|{ DEFINITION : "versionnee en"
    DEFINITION ||--o{ DOSSIER : encadre
    PERSONNE ||--o{ DOSSIER : depose
    DOSSIER ||--|{ ETAPE : traverse
    DOSSIER ||--o{ PIECE : contient
    DOSSIER ||--o{ VERIFICATION : contient
    DOSSIER ||--o| PAIEMENT : exige
    DOSSIER ||--o{ TACHE : "instruit par"
    DOSSIER ||--o{ COMPLEMENT : demande
    DOSSIER ||--o| ANNULATION : "clos par"
    DOSSIER ||--o{ DECISION : recoit
    DECISION ||--o| RECOURS : "contestee par"
    RECOURS ||--o| DECISION : "tranche par"
    DECISION ||--o| ACTE : aboutit
```

Un dossier reçoit une décision, puis une seconde si l'usager conteste la première.

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Démarche, définition | Administration responsable | Oui, catalogue |
| Dossier, étape, pièce, tâche, complément | Administration responsable | Oui, jusqu'au versement à l'archivage |
| Décision, annulation, recours | Administration responsable | Oui, avec le dossier |
| Vérification | Brique | Résultat seulement, non la donnée source |
| Paiement, remboursement | Brique Paiement | Référence |
| Acte | Administration responsable | Copie jusqu'à l'archivage |

## 7.3 Objets

Chaque objet est décrit par un JSON Schema, qui fait foi.

**Démarche**. C'est la fiche publique.

Schéma : `schemas/demarche.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_demarche` | chaîne | toujours | Identifiant de la démarche |
| `nom` | chaîne | toujours | Nom de la démarche |
| `administration` | chaîne | toujours | Code de l'administration responsable |
| `base_legale` | chaîne | toujours | Texte qui fonde la démarche |
| `public` | chaîne | toujours | Qui peut faire la démarche |
| `pieces` | liste | toujours | Pièces demandées et leur justification ; vide si aucune |
| `cout` | objet | toujours | `montant` et `devise` (`XOF`) ; montant nul si la démarche est gratuite |
| `regle_remboursement` | chaîne | si la démarche est payante | Sort des frais lorsque l'usager annule sa demande : `toujours`, `avant_instruction`, `jamais` |
| `delai_engagement` | durée | toujours | Délai annoncé à l'usager |
| `delai_recours` | durée | toujours | Délai pour contester une décision |
| `niveau_minimum` | chaîne | toujours | Niveau de garantie exigé : `eidas1`, `eidas2`, `eidas3` |
| `canaux` | liste | toujours | Canaux ouverts : `web`, `mobile`, `ussd`, `guichet`, `agent_ia` |
| `statut` | chaîne | toujours | `ouverte`, `fermee` |

**Définition de démarche**

Schéma : `schemas/definition.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_demarche` | chaîne | toujours | Démarche concernée |
| `version` | chaîne | toujours | Version de la définition |
| `date_effet` | date | toujours | Date à partir de laquelle la version s'applique aux nouveaux dossiers |
| `formulaire` | objet | toujours | Formulaire, décrit en JSON Schema |
| `verifications` | liste | toujours | Vérifications faites auprès des registres à la place des pièces : `registre`, `question` ; vide si aucune |
| `etapes` | liste | toujours | Étapes : `code`, `libelle`, `responsable`, `delai` |
| `processus` | adresse | si décrit en BPMN | Fichier BPMN 2.0 |
| `regles` | adresse | si décrites en DMN | Fichier DMN |

**Dossier**

Schéma : `schemas/dossier.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_dossier` | chaîne | toujours | Numéro de dossier ; provisoire tant qu'une saisie hors ligne n'est pas synchronisée |
| `demarche` | chaîne | toujours | Démarche |
| `version_definition` | chaîne | toujours | Version de la définition sous laquelle le dossier a été déposé |
| `demandeur` | chaîne | toujours | Identifiant dérivé de la personne concernée, ou identifiant de la personne morale au registre des entreprises |
| `type_demandeur` | chaîne | toujours | `personne` ou `personne_morale` |
| `acteur` | objet | si une autre personne ou un agent IA agit | `type` (`mandataire`, `agent_guichet`, `agent_ia`), `identifiant`, et `mandat` pour un mandataire |
| `canal` | chaîne | toujours | Canal de dépôt : `web`, `mobile`, `ussd`, `guichet`, `agent_ia` |
| `reponses` | objet | toujours | Réponses au formulaire |
| `statut` | chaîne | toujours | Voir le tableau des statuts |
| `date_depot` | date | sauf `brouillon` | Date de dépôt |
| `date_attendue` | date | sauf `brouillon` | Date à laquelle la décision est attendue |
| `reference_paiement` | chaîne | si la démarche est payante, après le dépôt | Référence de la demande de paiement |
| `date_cloture` | date | si `clos` | Date de clôture |
| `motif_cloture` | chaîne | si `clos` | `acceptation`, `refus`, `annulation` |

Statuts du dossier :

| Statut | Sens | Suite possible |
|---|---|---|
| `brouillon` | Commencé, non déposé | `depose`, ou effacement (DEM-EXT-04) |
| `depose` | Reçu, instruction non commencée | `en_instruction`, `clos` par annulation |
| `en_instruction` | Traité par l'administration | `a_completer`, `accepte`, `refuse`, `clos` par annulation |
| `a_completer` | En attente d'une réponse de l'usager | `en_instruction`, `clos` par annulation |
| `accepte` | Décision favorable ou partielle | `clos`, ou `en_reexamen` si la décision est partielle |
| `refuse` | Décision défavorable | `en_reexamen`, ou `clos` après le délai de recours |
| `en_reexamen` | Recours en cours | `accepte`, `refuse` |
| `clos` | Terminé, puis archivé | Aucune |

En cas d'abandon du recours, le dossier reprend le statut qu'il avait avant.

**Pièce**

Schéma : `schemas/piece.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_piece` | chaîne | toujours | Identifiant |
| `id_dossier` | chaîne | toujours | Dossier |
| `code` | chaîne | toujours | Code de la pièce dans la définition |
| `format` | chaîne | toujours | Type de fichier |
| `empreinte` | chaîne | toujours | Empreinte du fichier |
| `statut` | chaîne | toujours | `recue`, `acceptee`, `rejetee` |
| `motif` | chaîne | si `rejetee` | Raison du rejet, dans des termes compris de l'usager |

**Vérification**

Schéma : `schemas/verification.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_dossier` | chaîne | toujours | Dossier |
| `registre` | chaîne | toujours | Registre interrogé |
| `question` | chaîne | toujours | Question posée |
| `resultat` | chaîne | toujours | `oui`, `non`, `indetermine` |
| `horodatage` | horodatage | toujours | Date et heure de la réponse, en temps universel |

**Tâche d'instruction**

Schéma : `schemas/tache.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_tache` | chaîne | toujours | Identifiant |
| `id_dossier` | chaîne | toujours | Dossier |
| `etape` | chaîne | toujours | Code de l'étape |
| `responsable` | chaîne | toujours | Agent public ou service responsable |
| `realise_par` | objet | si réalisée | `type` (`agent_public`, `agent_ia`, `automate`), `identifiant` |
| `echeance` | date | toujours | Date limite |
| `statut` | chaîne | toujours | `a_faire`, `en_cours`, `suspendue`, `realisee`, `arretee` |

**Demande de complément**

Schéma : `schemas/complement.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_complement` | chaîne | toujours | Identifiant |
| `id_dossier` | chaîne | toujours | Dossier |
| `demande` | chaîne | toujours | Ce qui manque, dans des termes compris de l'usager |
| `pieces` | liste | si des pièces sont demandées | Codes des pièces attendues |
| `date_demande` | date | toujours | Date de la demande ; le délai d'engagement est suspendu |
| `date_reponse` | date | après réponse | Date de la réponse ; le délai reprend |
| `statut` | chaîne | toujours | `en_attente`, `repondu` |

**Décision**

Schéma : `schemas/decision.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_decision` | chaîne | toujours | Identifiant |
| `id_dossier` | chaîne | toujours | Dossier |
| `porte_sur` | chaîne | toujours | `demande` ou `recours` |
| `id_recours` | chaîne | si `porte_sur` vaut `recours` | Recours traité |
| `sens` | chaîne | toujours | `favorable`, `partielle`, `defavorable` |
| `issue` | chaîne | si `porte_sur` vaut `recours` | Première décision `maintenue` ou `revisee` |
| `decideur` | chaîne | toujours | Agent public qui décide |
| `projet_prepare_par` | chaîne | si un agent IA a préparé le projet | Identifiant de l'agent IA |
| `motif` | chaîne | si `partielle` ou `defavorable`, ou pour un recours | Raisons de la décision, dans des termes compris de l'usager |
| `date_notification` | horodatage | toujours | Mise à disposition de la décision |
| `date_limite_recours` | date | si `partielle` ou `defavorable`, sur la demande | Dernier jour pour contester en ligne |
| `voies_recours` | chaîne | si `partielle` ou `defavorable` | Voies ouvertes à l'usager, dont le juge |
| `acte` | chaîne | si un acte est délivré | Référence de l'acte cacheté |

**Annulation par l'usager**

Schéma : `schemas/annulation.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_dossier` | chaîne | toujours | Dossier |
| `acteur` | objet | si une autre personne ou un agent IA agit | `type` (`mandataire`, `agent_guichet`, `agent_ia`), `identifiant`, et `mandat` pour un mandataire |
| `motif` | chaîne | si l'usager le souhaite | Raison ; jamais exigée |
| `confirme_par_usager` | booléen | toujours | Toujours vrai : l'usager a confirmé après avoir lu les effets |
| `horodatage` | horodatage | toujours | Date et heure de la confirmation, en temps universel |
| `remboursement` | chaîne | attribué par la plateforme | `sans_objet`, `demande`, `non_prevu` |

**Recours**

Schéma : `schemas/recours.schema.json` *(à joindre)*

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_recours` | chaîne | attribué par la plateforme | Identifiant |
| `id_dossier` | chaîne | toujours | Dossier |
| `id_decision` | chaîne | toujours | Décision contestée |
| `acteur` | objet | si une autre personne ou un agent IA agit | `type` (`mandataire`, `agent_guichet`, `agent_ia`), `identifiant`, et `mandat` pour un mandataire |
| `motif` | chaîne | toujours | Ce que l'usager conteste, dans ses propres mots |
| `pieces` | liste | si l'usager en ajoute | Identifiants des pièces nouvelles |
| `date_depot` | horodatage | toujours | Date de dépôt ; pour une saisie hors ligne, celle du reçu provisoire |
| `date_attendue` | date | attribué par la plateforme | Date à laquelle la réponse est attendue |
| `statut` | chaîne | attribué par la plateforme | `depose`, `en_reexamen`, `traite`, `abandonne` |
