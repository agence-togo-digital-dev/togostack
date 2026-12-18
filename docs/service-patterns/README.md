# Patrons de service et d'interface

`togostack-patrons` · Version `0.2.0` · État : `Projet` · Mise à jour : `18/12/2026`

## En bref

Un usager qui a fait une démarche en ligne retrouve les mêmes gestes dans la suivante : se connecter, joindre une pièce, payer, signer, suivre sa demande. Les patrons de service fixent ces parcours types une fois pour toutes, pour tous les canaux : portail, mobile, messagerie, SMS et USSD (messages et codes courts sur téléphone simple), guichet assisté et agents IA.

| Patron | Ce que l'usager fait |
|---|---|
| `P-01` S'authentifier | Se connecter une seule fois avec son `e-ID`, ou se faire identifier au guichet |
| `P-02` Déposer une demande | Remplir un formulaire court, pré-rempli par ce que l'administration sait déjà |
| `P-03` Fournir une pièce | Ne fournir que ce que l'administration ne peut pas obtenir elle-même |
| `P-04` Payer | Payer par mobile, carte ou au guichet, et recevoir un reçu |
| `P-05` Signer | Signer un document ou donner son accord, avec une trace |
| `P-06` Suivre une demande | Savoir à tout moment où en est sa demande, et ce qu'on attend de lui |
| `P-07` Recevoir une décision | Recevoir la décision motivée, et une attestation vérifiable |
| `P-08` Dialoguer avec un agent IA | Poser ses questions, se faire aider, et pouvoir parler à un humain |
| `P-09` Être aidé au guichet | Faire la démarche avec un agent public, son accord étant tracé |
| `P-10` Contester | Contester une décision devant un agent public |

L'interface prend trois engagements. Personne n'est laissé de côté : chaque démarche a un canal assisté et, quand elle s'y prête, un canal SMS ou USSD. L'usager ne fournit pas deux fois la même information. Un agent IA n'est jamais le seul interlocuteur possible.

## Objet et état

Ce document fixe les patrons de service et d'interface communs à toutes les démarches numériques de l'État, et les règles de langue, d'accessibilité et de canal qui s'y appliquent.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-patrons` |
| Livrable | `B11` du catalogue, Patrons de service et d'interface |
| Version | `0.2.0` |
| État | `Projet` |
| S'appuie sur | Exigences transversales (`togostack-cfr`), exigences `ARC-09`, `QUA-04`, `QUA-09`, `QUA-12` à `QUA-14` ; contrat natif IA (`togostack-cfr-ia`), `AGT-09`, `AGT-13` ; briques Identité, Guichet et workflow, Paiements, Signature, Messagerie, Portefeuille |
| Mise à jour | 18 décembre 2026 ; non validé |

Les patrons s'appliquent à toute démarche publiée sur le guichet national des démarches administratives digitalisées (GNDAD) et à tout service numérique destiné aux usagers. Les démarches dématérialisées par le programme de digitalisation accélérée de l'administration publique (PDAAP) les appliquent dès leur conception.

## Contenu de la rubrique

| Page | Objet | État |
|---|---|---|
| [Principes de conception, accessibilité et inclusion](design-principles.md) | Six règles de conception, système de design de l'État, langues nationales et règles `PAT-12` à `PAT-14` | `Projet` |
| [Parcours types de l'usager](user-journeys.md) | Patrons `P-01` à `P-10` détaillés et règles `PAT-01` à `PAT-07` et `PAT-10` | `Projet` |
| [Interfaces conversationnelles](conversational-interfaces.md) | Règles du dialogue avec un agent IA (`P-08`), interfaces vocales et règles `PAT-08`, `PAT-09`, `PAT-15` | `Projet` |
| [Canaux et mode hors connexion](channels.md) | Matrice de couverture des cinq canaux, règles SMS et USSD et règle `PAT-11` | `Projet` |
