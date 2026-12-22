# Brique Identité

> **Statut :** projet, version 0.5, 22 décembre 2026. Arbitrages d'architecture rendus, fiche conforme au modèle de fiche et au socle commun, alignée sur la documentation de TogoConnect et enrichie des bonnes pratiques d'authentification, de la correspondance entre secteurs, des personnes morales et des agents IA sans usager ; reste soumise à la revue technique de l'ATD et de l'ANID et aux avis de l'ANCy et de l'IPDCP. Ne vaut pas spécification adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer. Les points restant à vérifier sont regroupés au chapitre 11.

La brique Identité de la TOGOSTACK permet à tout service numérique de l'État d'authentifier une personne, de recevoir une identité fiable et de tracer le consentement, sans gérer lui-même de comptes ni de mots de passe.

## Fiche d'identité

| | |
|---|---|
| **Code** | `IDN` |
| **Opérateur** | ATD, opérateur de TogoConnect |
| **Fournisseur d'identité fondationnel** | ANID |
| **Autorités de contrôle** | ATD, régulateur de la digitalisation de l'État ; ANCy ; IPDCP |
| **Version** | 0.5 |
| **Dépend de** | Échange de données (RSIA), PKI gouvernementale, Registres et référentiels, Notification et messagerie |
| **Utilisée par** | Toutes les briques et tous les services qui authentifient un usager ou un agent |

## Choix d'architecture

La brique repose sur trois choix d'architecture.

1. **Une fédération, TogoConnect, opérée par l'Agence Togo Digital (ATD).** Les services s'y raccordent une seule fois. TogoConnect ne crée pas d'identité : il relie les services aux fournisseurs d'identité.
2. **Un fournisseur d'identité fondationnel, l'Agence Nationale d'Identification (ANID).** Elle crée l'identité (NIU) et la prouve au moyen de l'e-ID.
3. **Des fournisseurs d'identité dérivés, ajoutables.** Ils authentifient des personnes dont l'identité a d'abord été établie auprès de l'ANID.

## Comment lire cette spécification

Le plan est celui du modèle de fiche de la TOGOSTACK, lui-même repris des fiches GovStack. Les exigences communes à toutes les briques figurent dans le socle commun et ne sont pas répétées ici. Chaque exigence propre porte un identifiant préfixé `IDN-` et un niveau :

| Niveau | Sens |
|---|---|
| **OBLIGATOIRE** | Condition de conformité à la brique |
| **RECOMMANDÉ** | Attendu, sauf justification documentée |
| **OPTIONNEL** | Laissé au choix de l'implémenteur |

## Ce que la brique n'impose pas

La brique fixe un contrat, pas un produit. Chaque fournisseur d'identité choisit son outil (eSignet, Keycloak ou autre), pourvu qu'il respecte le profil décrit aux chapitres 5 à 8.
