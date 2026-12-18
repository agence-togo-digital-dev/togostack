# Parcours types de l'usager

`togostack-patrons` · Version `0.2.0` · État : `Projet` · Mise à jour : `18/12/2026`

Les dix patrons de service (`P-01` à `P-10`) unifient les gestes que retrouve chaque usager d'une démarche publique à l'autre.

## P-01 S'authentifier

L'usager se connecte une fois avec son `e-ID`, par la brique Identité et délégation ; la session vaut pour toutes les démarches.

- Le bouton de connexion porte le même libellé et la même apparence partout.
- Le niveau de garantie demandé dépend de la démarche ; une démarche d'information n'exige pas de connexion.
- L'usager qui n'a pas d'`e-ID` est orienté vers le guichet assisté ou vers un autre moyen admis pour la démarche.
- L'usager voit et peut révoquer les délégations en cours à des agents IA ou à des tiers.

## P-02 Déposer une demande

- La démarche commence par une page qui dit ce qu'elle permet d'obtenir, les conditions, les pièces, le coût, le délai et les canaux possibles.
- Les informations détenues par l'administration sont pré-remplies, avec leur source ; l'usager peut signaler une erreur sans bloquer sa demande.
- Le formulaire est enregistré à chaque étape ; l'usager peut reprendre plus tard, sur un autre canal.
- À la fin, l'usager reçoit un récapitulatif et un numéro de suivi.

## P-03 Fournir une pièce

- Une pièce n'est demandée que si l'administration ne peut pas l'obtenir elle-même par le médiateur d'échange ou le portefeuille de l'usager.
- Une photo prise au téléphone est acceptée ; le poids est réduit avant l'envoi.
- Une attestation vérifiable du portefeuille vaut pièce justificative.

## P-04 Payer

- Le montant est affiché avant tout engagement, avec ce qu'il couvre.
- Les moyens de paiement proposés incluent le paiement par mobile ; le paiement au guichet reste possible.
- Un reçu est délivré immédiatement, par le canal choisi ; un paiement échoué n'est jamais débité deux fois.

## P-05 Signer et donner son accord

- L'usager voit ce qu'il signe ou ce qu'il accepte, en clair, avant de le faire.
- Le niveau de signature dépend de l'acte ; un simple accord, comme le partage d'une donnée, est recueilli et tracé par la brique Consentement.
- Un accord donné peut être retiré, quand la loi le permet, au même endroit.

## P-06 Suivre une demande

- Chaque demande a un état compréhensible : déposée, en cours d'examen, en attente d'un complément, décidée.
- L'usager est notifié à chaque changement d'état, par le canal de son choix : courriel, SMS, messagerie, notification de l'application.
- Quand un complément est demandé, la notification dit exactement quoi et avant quelle date.
- Le suivi est possible par SMS ou USSD, avec le numéro de suivi (`QUA-14`).

## P-07 Recevoir une décision

- La décision est motivée et dit comment la contester.
- Elle est délivrée en document et, quand c'est possible, sous forme d'attestation vérifiable dans le portefeuille de l'usager.
- Toute personne à qui l'usager la présente peut en vérifier l'authenticité.

## P-08 Dialoguer avec un agent IA

Le détail des règles de dialogue avec un agent IA figure dans la page dédiée aux [Interfaces conversationnelles](conversational-interfaces.md).

## P-09 Être aidé au guichet

Le canal assisté permet à un usager qui ne peut pas ou ne veut pas faire sa démarche seul de la faire avec un agent public (`QUA-13`). Par exemple, une commerçante du grand marché de Kara qui ne lit pas le français renouvelle sa carte de commerçant au guichet de la mairie, avec un agent public qui saisit la demande pour elle.

- L'agent public agit sous sa propre identité ; l'usager est enregistré comme bénéficiaire.
- L'accord de l'usager est recueilli et tracé avant toute action.
- L'usager repart avec son numéro de suivi et peut ensuite suivre sa demande seul, par SMS ou en ligne.
- Le guichet assisté peut s'appuyer sur un agent IA qui aide l'agent public, jamais sur un agent IA qui le remplace.

## P-10 Contester

- Toute décision indique la voie de contestation et le délai.
- L'usager peut contester en ligne, au guichet ou par courrier ; la contestation est examinée par un agent public (`AGT-13`).
- Si la décision a été préparée par un agent IA, l'usager peut demander à savoir sur quels éléments elle repose.

## Règles des parcours types

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PAT-01` | DOIT | Toute démarche publiée au guichet DOIT suivre les patrons P-01 à P-10 qui la concernent. | Revue | Nouveau |
| `PAT-02` | NE DOIT PAS | Une information détenue par une administration NE DOIT PAS être redemandée à l'usager ; elle est lue à la source et affichée pré-remplie. | Revue | Nouveau |
| `PAT-03` | DOIT | Une démarche DOIT commencer par une page qui en indique les conditions, les pièces, le coût, le délai et les canaux. | Revue | Nouveau |
| `PAT-04` | DOIT | Une démarche en cours DOIT être enregistrée à chaque étape, pour être reprise sur un autre canal. | Test | Nouveau |
| `PAT-05` | DOIT | Chaque demande DOIT avoir un numéro de suivi et un état parmi : déposée, en cours d'examen, en attente d'un complément, décidée. | Test | Nouveau |
| `PAT-06` | DOIT | L'usager DOIT être notifié à chaque changement d'état par le canal de son choix. | Test | Nouveau |
| `PAT-07` | DOIT | Une décision DOIT être motivée et indiquer la voie et le délai de contestation. | Revue | `AGT-13` |
| `PAT-10` | DOIT | Au guichet assisté, l'agent public DOIT agir sous sa propre identité, après avoir tracé l'accord de l'usager. | Test | `QUA-13` |
