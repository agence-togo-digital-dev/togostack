# 2. Description

## 2.1 Objet

Créer un espace sectoriel, y tenir les registres du secteur, certifier les acteurs, partager les données d'une personne entre ces acteurs avec son accord, et tracer chaque accès.

## 2.2 Différence avec la brique GovStack correspondante

GovStack ne comporte pas de brique équivalente. La fiche s'inspire des espaces de données sectoriels et des infrastructures nationales de santé numérique.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Ministère sectoriel** | Gouverne l'espace, tient ses registres, fixe les règles d'accès |
| **Opérateur technique** | Héberge et exploite |
| **Acteur certifié** | Établissement, professionnel ou fournisseur de logiciel admis dans l'espace |
| **Organisme de certification** | Contrôle la conformité des acteurs et de leurs logiciels [à désigner] |
| **Personne concernée** | Patient, exploitant agricole… : donne son accord, consulte les accès |

## 2.4 Vue d'ensemble : l'espace santé

```
 Hôpital A            Hôpital B            Laboratoire, pharmacie, assureur
 (son fournisseur     (un autre            (acteurs certifiés)
  de dossier médical)  fournisseur)
        │                  │                        │
        └────── réseau privé (VPN ou SD-WAN), TLS mutuel, FHIR ──────┘
                               │
                 ESPACE SÉCURISÉ SANTÉ
                 Registres : patients · professionnels · formations sanitaires
                 Dossier médical partagé national : résumé du patient
                 Consentements · journal des accès · terminologies
```

Chaque formation sanitaire garde son propre logiciel et son propre fournisseur. L'espace conserve de manière centralisée les informations du patient utiles à tous, pour qu'elles soient réutilisables dans chaque formation sanitaire.

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Identité** | L'identifiant dérivé du secteur, l'authentification des professionnels et des patients | La nomenclature du secteur |
| **Échange de données** | Le raccordement des acteurs, publics et privés | Les services du secteur |
| **Signature** | Le cachet des documents, la signature des professionnels | Rien |
| **Registres** | Le contrat commun des registres ; les référentiels | Les registres sectoriels |
| **Catalogue** | La classification | La description des jeux de données de l'espace |
| **Archivage** | La conservation à long terme | Les documents à verser |

## 2.6 Hors périmètre

* Logiciels métier des acteurs (dossier patient de l'hôpital, gestion d'officine).
* Règles professionnelles du secteur.
* Recherche et statistique, servies par des produits de données dérivés et pseudonymisés.
