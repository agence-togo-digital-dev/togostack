# Brique Signature électronique

> **Statut :** projet, version 0.1, 20 décembre 2026. Premier jet ; ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Signature électronique permet à une personne de signer, à une administration de cacheter un document, et à quiconque de vérifier qu'un document est authentique et n'a pas été modifié.

## Fiche d'identité

| | |
|---|---|
| **Code** | `SIG` |
| **Opérateur** | CDA, opérateur de la PKI gouvernementale |
| **Autorités de contrôle** | ANCy, régulateur de la digitalisation de l'État |
| **Version** | 0.1 |
| **Dépend de** | PKI gouvernementale, Identité |
| **Utilisée par** | Démarches, Archivage, Échange de données, Espaces sectoriels, tout service qui délivre un acte |

## Choix d'architecture

1. **La signature à distance.** La clé du signataire est conservée dans un dispositif protégé chez le prestataire ; le signataire l'active en s'authentifiant par TogoConnect. Aucune carte ni lecteur n'est exigé de l'usager.
2. **Trois objets distincts :** la signature d'une personne, le cachet d'une administration, l'horodatage.
3. **Un document délivré par l'État se vérifie par tous**, en ligne ou par un code imprimé sur le document.
