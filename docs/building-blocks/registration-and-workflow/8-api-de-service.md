# 8. API de service

## 8.1 Interfaces offertes

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/demarches` | GET | Catalogue des démarches |
| `/demarches/{id}` | GET | Lire la fiche publique |
| `/demarches/{id}/definition` | GET | Formulaire et pièces |
| `/dossiers` | POST | Déposer, ou enregistrer un brouillon |
| `/dossiers` | GET | Lister ses dossiers |
| `/dossiers/{id}` | GET | Suivre |
| `/dossiers/{id}` | PATCH | Compléter un brouillon ou le déposer |
| `/dossiers/{id}/complements` | POST | Répondre à une demande de complément |
| `/dossiers/{id}/annulation` | POST | Annuler sa demande |
| `/dossiers/{id}/recours` | POST | Contester une décision |
| `/dossiers/{id}/recours` | GET | Suivre un recours |
| `/dossiers/{id}/recours` | DELETE | Abandonner un recours |
| `/dossiers/{id}/taches` | GET, POST | Instruction, pour l'administration |
| `/dossiers/{id}/decisions` | GET | Lire les décisions |
| `/dossiers/{id}/decisions` | POST | Enregistrer une décision ou une réponse à un recours, pour l'administration |

Définition complète : `openapi/demarches.openapi.yaml` *(à joindre)*.

Exemple : un usager conteste un refus. Les identifiants sont fictifs.

```json
{
  "id_dossier": "DN-2026-004512",
  "id_decision": "DEC-88120",
  "motif": "La copie jugée illisible était nette. J'en joins une nouvelle.",
  "pieces": ["P-7741"],
  "date_depot": "2026-12-22T09:30:00Z"
}
```

## 8.2 Interfaces exigées

De l'application métier d'une administration, si elle instruit hors plateforme : réception d'un dossier et retour d'état ; réception d'une annulation et d'un recours, avec arrêt ou reprise de l'instruction.

De la brique Paiement : encaissement et `/demandes/{reference}/remboursements`. De la brique Identité : `/correspondances`, lorsque l'administration relève d'un autre secteur que la plateforme.

## 8.3 Codes d'erreur

| Code | Sens |
|---|---|
| `tg_piece_manquante` | Une pièce exigée n'est pas jointe |
| `tg_niveau_insuffisant` | Le niveau de garantie est inférieur à celui de la démarche |
| `tg_demarche_fermee` | La démarche n'accepte plus de dépôt |
| `tg_dossier_inconnu` | Aucun dossier ne correspond, ou l'appelant n'y a pas accès |
| `tg_mandat_invalide` | Le mandat ne couvre pas cette action (code de la brique Identité) |
| `tg_decision_deja_prise` | L'annulation n'est plus possible, la décision est signée |
| `tg_decision_non_contestable` | La décision est entièrement favorable, ou répond déjà à un recours |
| `tg_delai_recours_expire` | La date limite de recours est passée |
| `tg_recours_deja_depose` | Un recours est déjà en cours ou a déjà été traité |
| `tg_instructeur_deja_intervenu` | L'agent public chargé du réexamen a pris part à la première décision |
| `tg_confirmation_requise` | L'usager doit confirmer lui-même l'action (code de la brique Concepteur d'agents et de MCP) |

## 8.4 Outils MCP

Outils que le serveur MCP de la brique propose aux agents IA. Les niveaux sont ceux de la brique Concepteur d'agents et de MCP. Un outil de niveau `acte_a_fort_enjeu` n'aboutit qu'après confirmation de l'usager, hors de la conversation.

| Outil | Rôle | Niveau | Jeton |
|---|---|---|---|
| `chercher_demarche` | Chercher une démarche et lire sa fiche publique | `lecture` | Délégué ou propre |
| `suivre_dossiers` | Lire l'état des dossiers de l'usager | `lecture` | Délégué |
| `preparer_demande` | Remplir un brouillon | `ecriture` | Délégué |
| `deposer_demande` | Déposer une demande relue par l'usager | `acte_a_fort_enjeu` | Délégué |
| `repondre_complement` | Répondre à une demande de complément | `acte_a_fort_enjeu` | Délégué |
| `annuler_demande` | Annuler une demande | `acte_a_fort_enjeu` | Délégué |
| `contester_decision` | Déposer un recours rédigé avec l'usager | `acte_a_fort_enjeu` | Délégué |
| `signaler_dossiers` | Lister pour un agent public les dossiers incomplets ou en retard | `lecture` | Propre |
| `preparer_instruction` | Joindre au dossier une synthèse ou un projet de décision | `ecriture` | Propre |

Ne sont pas exposés aux agents IA : la décision, la réponse à un recours, le changement de statut d'un dossier (hors annulation confirmée par l'usager) et la demande de remboursement.
