# Brique Paiement

> **Statut :** projet, version 0.1, 20 décembre 2026. Premier jet ; ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Paiement permet à tout service de l'État d'encaisser un paiement ou de verser une somme à une personne, par le moyen de paiement que celle-ci utilise.

## Fiche d'identité

| | |
|---|---|
| **Code** | `PAI` |
| **Opérateur** | [Trésor public ou ATD — à désigner] |
| **Autorités de contrôle** | [Ministère chargé des finances], BCEAO pour les prestataires de paiement, IPDCP |
| **Version** | 0.1 |
| **Dépend de** | Identité, Registres, Notification, Échange de données |
| **Utilisée par** | Démarches, programmes de transferts, Espaces sectoriels |

## Choix d'architecture

1. **Un point d'entrée unique pour les services**, dans les deux sens : encaisser et verser.
2. **Plusieurs prestataires de paiement branchés derrière** : monnaie mobile, banques, cartes, [plateforme interopérable régionale]. La brique ne détient pas les fonds.
3. **Une référence de paiement unique**, qui relie le dossier, l'opération et l'écriture comptable.
