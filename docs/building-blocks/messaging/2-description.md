# 2. Description

## 2.1 Objet

Envoyer un message, suivre sa remise, recevoir une réponse, et tenir les préférences de contact et la boîte de réception de chaque usager.

## 2.2 Différence avec la brique GovStack correspondante

La brique Messaging de GovStack traite l'envoi et la réception. La présente fiche ajoute la voix en langues nationales, la lutte contre l'hameçonnage, la boîte de réception et la notification à valeur de preuve.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **ATD** | Opère le service, tient les modèles et les expéditeurs |
| **Service émetteur** | Demande l'envoi |
| **Fournisseur de canal** | Achemine : opérateur mobile, service de courriel, messagerie |
| **Usager** | Reçoit, répond, règle ses préférences, garde ou supprime le contenu de sa boîte |
| **Représentant d'une personne morale** | Ouvre la boîte de l'entreprise ou de l'association, en vertu d'un mandat |

## 2.4 Vue d'ensemble

```
 Service ──► brique Notification ──► choix du canal ──► SMS · voix · courriel
                 │   (modèle, préférences)              messagerie · boîte de réception
                 └──► suivi de remise ──► service
 Usager ──► réponse ──► brique ──► service ou agent IA

 Système d'envoi    : contenu et coordonnées effacés après [durée] ; trace de remise gardée
 Boîte de réception : messages et actes gardés jusqu'à ce que l'usager les supprime
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Identité** | L'identifiant dérivé et la correspondance entre secteurs ; l'authentification et les mandats pour la boîte de réception ; le numéro vérifié de l'usager, s'il est disponible | L'envoi des avertissements de sécurité (IDN-FRA-02). Les codes à usage unique restent envoyés par les fournisseurs d'identité |
| **Échange de données** | Le transport des demandes d'envoi, du suivi et des réponses | Rien |
| **Signature électronique** | L'horodatage des notifications à valeur de preuve | Rien |
| **Démarches, Paiement, Décisionnel, Espaces sectoriels** | Les demandes d'envoi | La remise des messages, des reçus et des alertes |
| **Concepteur d'agents et de MCP** | Les règles communes des serveurs MCP | Les messages entrants à traiter |

## 2.6 Hors périmètre

* Codes à usage unique d'authentification (fournisseurs d'identité).
* Messagerie interne des agents publics.
* Conservation de l'original d'un acte : elle revient à l'administration qui l'a délivré et à la brique Archivage.
* Campagnes d'information générale non liées à un service [à trancher].
