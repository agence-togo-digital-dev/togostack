# Brique Notification et messagerie

> **Statut :** projet, version 0.2, 22 décembre 2026. Fiche complétée par la séparation entre le système d'envoi, qui efface, et la boîte de réception, que l'usager conserve ; par la correspondance entre secteurs ; et par les messages aux entreprises. Schémas JSON et fichier OpenAPI fournis. Reste soumise à la revue technique de l'ATD et des opérateurs, et aux avis de l'ANCy et de l'IPDCP. Ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Notification et messagerie permet à tout service de l'État de prévenir un usager et d'échanger avec lui, sur le canal que celui-ci utilise réellement.

## Fiche d'identité

| | |
|---|---|
| **Code** | `NOT` |
| **Opérateur** | ATD |
| **Autorités de contrôle** | ATD, régulateur de la digitalisation de l'État ; ANCy ; IPDCP ; ARCEP, pour les communications électroniques |
| **Version** | 0.2 |
| **Dépend de** | Identité, Échange de données (RSIA), Signature électronique |
| **Utilisée par** | Démarches, Paiement, Identité, Décisionnel, Espaces sectoriels, Concepteur d'agents et de MCP |

## Choix d'architecture

1. **Un seul service d'envoi pour toute l'administration**, avec des expéditeurs officiels reconnaissables : l'usager sait distinguer un vrai message d'une fraude.
2. **Le canal est celui de l'usager** : SMS par défaut, voix en langue nationale, courriel, messagerie instantanée, boîte de réception en ligne.
3. **Le message annonce, l'espace sécurisé contient.** Aucune donnée sensible ne voyage par SMS ou courriel.
4. **Le système d'envoi efface, la boîte de l'usager garde.** Le premier ne conserve que la trace de la remise. La seconde appartient à l'usager, qui décide seul de supprimer un message ou un acte.
5. **La brique ne reçoit jamais le NIU.** Elle connaît chaque usager par un identifiant qui lui est propre, obtenu auprès de TogoConnect.
