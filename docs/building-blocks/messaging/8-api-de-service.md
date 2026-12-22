# 8. API de service

## 8.1 Interfaces offertes

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/messages` | POST | Envoyer |
| `/messages/{id}` | GET | Suivre la remise |
| `/messages/{id}/preuve` | GET | Lire la preuve de notification |
| `/modeles` | GET, POST | Gérer les modèles |
| `/preferences` | GET, PUT | Préférences de l'usager connecté |
| `/boite/messages` | GET | Boîte de réception de l'usager connecté |
| `/boite/messages/{id}` | GET | Lire un élément |
| `/boite/messages/{id}` | DELETE | Supprimer un élément |
| `/boite/messages/{id}/restauration` | POST | Récupérer un élément supprimé |
| `/boite/messages/{id}/reponses` | POST | Répondre |
| `/boite/export` | GET | Télécharger tout le contenu de la boîte |

Les services appellent la brique par le RSIA. L'usager accède à sa boîte avec le jeton remis par TogoConnect ; pour une personne morale, ce jeton indique l'entreprise représentée (`tg_organisation`).

Définition complète : `openapi/notification.openapi.yaml` *(à joindre)*.

Exemple : un hôpital envoie un rappel de rendez-vous. Les identifiants sont raccourcis.

```json
{
  "id_demande": "0f6a3c52-8d1e-4b7a-9c44-5e2f7b1a9d30",
  "service": "hopital-rendez-vous",
  "id_dossier": "RDV-2026-1187",
  "destinataire": { "type": "personne", "identifiant": "A12", "secteur": "sante" },
  "modele": "rappel-rendez-vous",
  "valeurs": { "date": "2026-12-28", "heure": "09:00" },
  "priorite": "normal",
  "valeur_de_preuve": false
}
```

Le service ne reçoit en retour que le suivi :

```json
{
  "id_message": "MSG-2026-000412",
  "service": "hopital-rendez-vous",
  "statut": "remis",
  "tentatives": [
    { "canal": "sms", "horodatage": "2026-12-22T09:41:07Z", "statut": "remis" }
  ]
}
```

## 8.2 Interfaces exigées

De la brique Identité : `/correspondances`, pour traduire l'identifiant du destinataire ; authentification et mandats pour la boîte. De la brique Signature électronique : `/horodatages`. Du service : une adresse de rappel pour le suivi et les réponses. Des fournisseurs de canal : SMPP ou API pour le SMS, SMTP pour le courriel.

## 8.3 Codes d'erreur

| Code | Sens |
|---|---|
| `tg_modele_inconnu` | Le modèle n'existe pas ou n'est pas en service |
| `tg_valeur_manquante` | Un champ attendu par le modèle n'est pas fourni |
| `tg_destinataire_inconnu` | L'identifiant ne correspond à aucune personne |
| `tg_correspondance_non_autorisee` | La convention ne prévoit pas cette correspondance (code de la brique Identité) |
| `tg_plafond_depasse` | Le nombre de messages autorisé est atteint |
| `tg_aucun_canal` | Aucun canal ne permet de joindre l'usager |
| `tg_refus_usager` | L'usager refuse ce type de message |
| `tg_accord_absent` | L'usager n'a pas accepté la notification à valeur de preuve en ligne |
| `tg_message_inconnu` | Aucun message ne correspond, ou l'appelant n'y a pas accès |
| `tg_niveau_insuffisant` | Le niveau de garantie est inférieur à celui qu'exige le document |
| `tg_mandat_invalide` | Le mandat ne permet pas d'ouvrir cette boîte (code de la brique Identité) |
| `tg_confirmation_requise` | L'usager doit confirmer lui-même l'action (code de la brique Concepteur d'agents et de MCP) |

## 8.4 Outils MCP

Outils que le serveur MCP de la brique propose aux agents IA. Les niveaux sont ceux de la brique Concepteur d'agents et de MCP. Un outil de niveau `acte_a_fort_enjeu` n'aboutit qu'après confirmation de l'usager, hors de la conversation.

| Outil | Rôle | Niveau | Jeton |
|---|---|---|---|
| `envoyer_message` | Envoyer un message, dans les limites de NOT-AGT-03 et NOT-AGT-05 | `ecriture` | Délégué ou propre |
| `suivre_message` | Lire le suivi de remise d'un message envoyé | `lecture` | Délégué ou propre |
| `lister_boite` | Lister les messages de l'usager | `lecture` | Délégué |
| `lire_message` | Lire un message ou un document de la boîte | `lecture` | Délégué |
| `lire_preferences` | Lire les préférences de l'usager | `lecture` | Délégué |
| `supprimer_message` | Supprimer un élément de la boîte | `acte_a_fort_enjeu` | Délégué |
| `modifier_preferences` | Changer un canal, une langue ou une coordonnée | `acte_a_fort_enjeu` | Délégué |

Ne sont pas exposés aux agents IA : l'approbation d'un modèle, la correspondance entre secteurs, l'export de la boîte et la preuve de notification.
