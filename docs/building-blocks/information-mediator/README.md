# Brique Échange de données

> **Statut :** validée, version 1.0, 22 décembre 2026. Version V1 adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Échange de données permet à une administration d'obtenir une donnée auprès de celle qui la détient, de machine à machine, avec la preuve de l'échange.

## Fiche d'identité

| | |
|---|---|
| **Code** | `ECH` |
| **Opérateur** | ATD (cellule RSIA), avec l'appui technique de la CDA |
| **Autorités de contrôle** | ATD, régulateur de la digitalisation de l'État ; Comité de pilotage du RSIA ; ANCy ; IPDCP |
| **Version** | 1.0 |
| **Dépend de** | Identité, PKI gouvernementale, Signature électronique (horodatage), Registres et référentiels |
| **Utilisée par** | Toutes les briques qui échangent des données entre organismes |

## Choix d'architecture

1. **Un réseau décentralisé, le RSIA, fondé sur X-Road.** La donnée reste chez son détenteur ; elle circule de serveur de sécurité à serveur de sécurité, sans transiter par un point central.
2. **Chaque échange est signé, horodaté et journalisé** chez les deux parties : il vaut preuve.
3. **L'accès s'ouvre service par service et consommateur par consommateur**, toujours par une convention de partage de données. Être membre du RSIA ne donne accès à aucun service.
