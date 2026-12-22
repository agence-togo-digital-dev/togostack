# 2. Description

## 2.1 Objet

Recevoir un versement, le conserver intact, le retrouver, le communiquer à qui y a droit, puis l'éliminer ou le transférer aux archives définitives.

## 2.2 Différence avec la brique GovStack correspondante

GovStack ne comporte pas de brique d'archivage. La présente fiche s'appuie sur le modèle OAIS et sur les normes d'archivage à valeur de preuve.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Service versant** | Administration qui produit le document et en reste responsable |
| **Opérateur** | Exploite le système d'archivage |
| **Autorité nationale des archives** | Fixe le référentiel de conservation, autorise les éliminations, reçoit les archives définitives |
| **Demandeur** | Personne ou service qui consulte une archive |

## 2.4 Vue d'ensemble

```
 Gestion documentaire        Système d'archivage mutualisé        Archives
 de l'administration  ─────►  versement ─ conservation ─ accès ──► définitives
 (documents vivants)          empreinte, horodatage, journal       (autorité des archives)
                                        │
                                        └──► élimination autorisée, avec attestation
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Signature** | Horodatage, cachet, vérification des signatures à l'entrée | La conservation des documents signés |
| **Identité** | L'authentification des demandeurs | Rien |
| **Registres** | Les codes des administrations | Rien |
| **Démarches** | Rien | La conservation des dossiers clos |

## 2.6 Hors périmètre

* Gestion documentaire courante et parapheur.
* Numérisation des archives papier (chantier distinct).
* Sauvegarde des systèmes : une sauvegarde n'est pas une archive.
