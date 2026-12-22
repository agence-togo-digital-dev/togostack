# 11. Points ouverts

## 11.1 Décisions arrêtées

| Sujet | Décision | Date |
|---|---|---|
| Régulateur | L'ATD est le régulateur de la TOGOSTACK | 14 décembre 2026 |
| Acteurs privés | Réseau VPN ou SD-WAN, TLS côté serveur et côté client | Avant le 20 décembre 2026 |
| Vérifications d'identité | L'ANID expose `verify` et `getAttributes` par le RSIA | 19 décembre 2026 |
| Accès entre administrations | Une convention signée est toujours exigée ; l'accès « libre entre membres » disparaît | 22 décembre 2026 |
| Correspondance entre secteurs | TogoConnect traduit l'identifiant pour les seules briques autorisées, avec une trace | 22 décembre 2026 |

## 11.2 Points à vérifier sur l'existant

| Point | Auprès de | Chapitres concernés |
|---|---|---|
| Version de X-Road en service (7.3 au minimum pour l'administration par API). La version 7.8.3 du 7 septembre 2026 corrige plusieurs failles de sécurité, dont une sur la vérification des signatures | CDA, ANCy | 5, 8 |
| Effet de la version 8, en préparation : elle prévoit une option qui refuse les appels au protocole de la version 7 | CDA | 8 |
| Services déjà publiés et membres admis ; accès ouverts sans convention | Cellule RSIA | 6 |
| Capacité de l'horodatage à suivre le volume | CDA | 5 |
| Mécanisme d'événements déjà en place chez un membre, à rapprocher de l'interface décrite ici | CDA, membres | 6.5, 8.1 |
| Contrôle, à travers les serveurs de sécurité, du lien entre un jeton et le certificat de son porteur (IDN-EXT-01) : le fournisseur ne voit que le certificat du serveur de sécurité | ATD, CDA | 6.8 |
| Contenu de la convention type (document 04) : événements, secteurs, usage par des agents IA | Cellule RSIA, IPDCP | 6.3 |
| Adresses de publication des schémas et des interfaces | ATD | 7, 8 |

## 11.3 Valeurs à fixer

| Valeur | Par |
|---|---|
| Disponibilité cible des composants centraux, [99,5 %] | Comité de pilotage |
| Durée de validité de la configuration, pendant laquelle les échanges continuent sans les composants centraux | CDA |
| Durée de conservation des journaux de messages | Comité de pilotage, après avis de l'IPDCP |
| Délai de réponse à une demande de convention, [15] jours ouvrés | Comité de pilotage |
| Date limite pour régulariser les accès ouverts sans convention | Comité de pilotage |
| Durée de présentation d'un événement sans accusé de réception, [7] jours, et de conservation de la liste des événements envoyés, [30] jours | ATD, CDA |
| Cercles d'acteurs privés et services ouverts à chacun | Comité de pilotage |

## 11.4 Propositions de la version 0.2, à valider

Ces choix n'ont pas encore été arbitrés.

| Sujet | Proposition | À valider par |
|---|---|---|
| Envoi des événements | Le fournisseur prévient directement chaque abonné ; aucun composant central ne redistribue les événements | ATD, CDA |
| Demande de convention | Réponse sous [15] jours ouvrés, refus motivé, recours devant le comité de pilotage | Comité de pilotage |
| Accès existants sans convention | Régularisés avant le [date], sinon fermés | Comité de pilotage |
| Traduction de l'identifiant | Demandée par le fournisseur, jamais par le consommateur | ATD, IPDCP |
| Agents IA | Un accès leur est fermé tant que la convention ne dit pas le contraire | ATD, IPDCP |
