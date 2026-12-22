# 2. Description

## 2.1 Objet

La brique fournit cinq capacités : exposer un service de données, consommer un service, prouver un échange, découvrir les services disponibles, prévenir d'un changement.

## 2.2 Différence avec la brique GovStack correspondante

La brique Information Mediator de GovStack décrit le même principe. La présente fiche y ajoute l'ouverture encadrée aux acteurs privés, l'exposition des services aux agents IA et le renvoi à une gouvernance déjà écrite (dossier RSIA). Pour les événements, GovStack décrit une couche commune qui reçoit et redistribue les messages ; ici, le fournisseur prévient directement chaque abonné, pour qu'aucun point central ne sache qui suit quoi.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Cellule RSIA (ATD)** | Admet les membres, tient le registre des membres, le catalogue des services et la liste des conventions |
| **CDA** | Exploite les composants centraux ; délivre les certificats |
| **Membre fournisseur** | Expose un service et en répond ; signe les conventions et ouvre les droits d'accès |
| **Membre consommateur** | Appelle un service dans la limite de sa convention |
| **Abonné** | Membre consommateur qui reçoit les événements d'un service |
| **IPDCP** | Reçoit les conventions qui portent sur des données personnelles |
| **Comité de pilotage** | Adopte la charte, tranche les litiges |

## 2.4 Vue d'ensemble

```
 Système du         Serveur de                Serveur de         Système du
 consommateur ────► sécurité A ═══ mTLS ════► sécurité B ────►   fournisseur
                        │      message signé       │
                        └──── journal ─────────────┘
                 Composants centraux : registre des membres, configuration, horodatage
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **PKI gouvernementale** | Certificats d'authentification et de signature des serveurs | Rien |
| **Signature électronique** | Horodatage des journaux de messages | Rien |
| **Autres briques** | Rien | Le transport de leurs échanges entre organismes |
| **Registres et référentiels** | Codes des administrations | Le transport des interrogations de registres |
| **Identité** | L'identifiant dérivé qui désigne une personne, la correspondance entre secteurs, les jetons délégués et les jetons propres des agents IA | Le transport de `verify`, de `getAttributes` et des interrogations du registre des entreprises |
| **Catalogue des données** | Rien | La liste des services publiés |

Identité et Échange de données dépendent l'une de l'autre. Un échange qui ne concerne pas une personne fonctionne sans TogoConnect ; une connexion d'usager fonctionne sans interroger l'ANID par le RSIA.

## 2.6 Hors périmètre

* Contenu métier des services : il relève de chaque fournisseur.
* Authentification des usagers (brique Identité).
* Transferts de masse vers le lac de données (brique Lac et produits de données).
* Publication de données ouvertes à tous, comme la liste des communes : elle se fait sur un site public, sans passer par le RSIA.
