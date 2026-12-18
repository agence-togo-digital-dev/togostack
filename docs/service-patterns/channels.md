# Canaux et mode hors connexion

`togostack-patrons` · Version `0.2.0` · État : `Projet` · Mise à jour : `18/12/2026`

## Ce que chaque canal offre

| Patron | Portail et mobile | Messagerie instantanée | SMS | USSD | Guichet assisté |
|---|---|---|---|---|---|
| `P-01` S'authentifier | Oui | Oui | Non | Code à usage unique | Oui |
| `P-02` Déposer une demande | Oui | Démarches simples | Non | Démarches simples | Oui |
| `P-03` Fournir une pièce | Oui | Oui | Non | Non | Oui |
| `P-04` Payer | Oui | Oui | Lien ou code | Oui | Oui |
| `P-05` Signer | Oui | Accord simple | Non | Accord simple | Oui |
| `P-06` Suivre | Oui | Oui | Oui | Oui | Oui |
| `P-07` Recevoir une décision | Oui | Oui | Avis de décision | Avis de décision | Oui |
| `P-08` Agent IA | Oui | Oui | Non | Non | Aide à l'agent public |
| `P-10` Contester | Oui | Oui | Non | Non | Oui |

## SMS et USSD

Les usagers sans smartphone ni connexion Internet suivent leurs démarches et réalisent les plus simples par SMS ou USSD. Les SMS et les menus USSD passent par la brique Messagerie et notifications, avec un numéro court unique pour l'État. Un message ne contient jamais de donnée sensible : il renvoie au numéro de suivi ou au guichet.

## Fonctionnement hors connexion

Sur les sites isolés à connexion absente ou intermittente, les démarches assistées s'appuient sur l'[architecture embarquée du profil Périphérie](../architecture/deployment-profiles.md#seconde-partie-architecture-embarquee-pour-les-environnements-contraints) (`togostack-embarque`).

## Règles des canaux

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PAT-11` | NE DOIT PAS | Un SMS ou un message USSD NE DOIT PAS contenir de donnée classée Restreint. | Revue | Nouveau |
