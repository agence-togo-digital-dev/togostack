# Brique Registres et référentiels

> **Statut :** projet, version 0.2, 22 décembre 2026. Fiche complétée par la découverte des registres, les réponses graduées, les droits d'accès et, à titre facultatif, les attestations vérifiables ; schémas JSON et fichier OpenAPI fournis. Reste soumise à la revue technique de l'ATD et des teneurs, et aux avis de l'ANCy et de l'IPDCP. Ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Registres et référentiels donne à chaque donnée de référence de l'État une source unique, tenue par l'administration compétente et interrogeable par les autres.

## Fiche d'identité

| | |
|---|---|
| **Code** | `REG` |
| **Opérateur** | Chaque administration teneuse de registre ; coordination par l'ATD |
| **Autorités de contrôle** | ATD, régulateur de la digitalisation de l'État ; ANCy ; IPDCP |
| **Version** | 0.2 |
| **Dépend de** | Échange de données (RSIA), Identité, Signature électronique |
| **Utilisée par** | Identité, Démarches, Paiement, Archivage, briques de données, Espaces sectoriels, Concepteur d'agents et de MCP |

## Choix d'architecture

1. **Un registre de référence par donnée, un seul teneur.** Les autres administrations interrogent ; elles ne recopient pas.
2. **L'accès passe par le RSIA**, avec une réponse minimale par défaut. Un registre répond à la question posée ; il n'envoie pas le dossier.
3. **Les référentiels communs** (découpage territorial, administrations, secteurs, nomenclatures) sont publics, versionnés et gratuits.
4. **Chaque registre est décrit, et son contenu reste chez son teneur.** Une liste commune permet de trouver le bon registre sans voir aucun enregistrement.
5. **Les attestations vérifiables sont facultatives.** Un registre qui n'en délivre pas est pleinement conforme à la brique.
