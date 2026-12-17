# Gestion du contexte, délégation et contrôle des actions

> **Exigences associées :** `togostack-cfr-ia#IA-03`, `IA-04`, `IA-06`, `IA-07`, `IA-11`, `IA-12`, `AGT-03`, `AGT-04`, `AGT-08` · **Disponibilité :** `Documentée`

## En bref

Un agent IA n'agit jamais avec des privilèges techniques généraux : il opère sous l'**identité déléguée** de l'usager final, avec une chaîne de délégation intacte, des plafonds d'exécution stricts et une séparation stricte entre données lues et consignes.

## Délégation d'identité et chaîne de sous-agents

Les mécanismes normatifs sont définis conjointement par le [Contrat natif IA](ai-native-contract.md) et la brique [Identité et délégation](../building-blocks/identity/05-functional-requirements.md) (`FR-13` à `FR-19`, `FR-28`, `FR-29`) :

- **Jeton délégué (`IA-03`, `FR-13` à `FR-16`)** : obtenu par échange de jeton (`RFC 8693`), il nomme à la fois l'usager (`sub`) et l'agent IA (`act`), vise une brique destinataire unique (`aud`), porte une durée courte et est borné à l'intersection des droits de l'usager et du périmètre déclaré au [Registre des agents](../building-blocks/agent-registry/README.md).
- **Preuve de possession (`IA-12`, `FR-29`)** : le jeton délégué devrait être lié à son détenteur via `DPoP` (`RFC 9449`) ou certificat client (`RFC 8705`).
- **Sous-agents (`AGT-03`, `FR-17`)** : le champ `act` emboîté conserve l'ensemble de la chaîne de délégation sans jamais élargir les droits.
- **Tâches planifiées sans usager (`FR-19`)** : un agent travaillant sans usager agit sous sa propre identité technique, jamais sous celle d'une personne.
- **Tâches longues (`FR-28`)** : délégation explicite, indépendante de la session, bornée dans le temps et révocable.

> **Point de vigilance technique (`Identité § 12` & `A8`) :** la prise en charge du champ `act` et de l'assertion MCP dans Keycloak est encore en préversion/expérimentale ; la traversée du jeton délégué dans le `RSIA` reste à tester avant ouverture au public.

## Maîtrise du contexte et protection contre l'injection de consignes

- **Séparation données / consignes (`IA-11`, `AGT-08`)** : tout contenu saisi par un tiers ou lu depuis un document est traité comme une donnée, jamais comme une consigne exécutable.
- **Métadonnées de contexte (`IA-06`)** : toute donnée renvoyée à un agent IA porte sa source, sa date et son niveau de classification.
- **Limitation de débit et plafonds (`IA-07`, `AGT-04`)** : chaque brique limite le débit et le volume des appels par agent ; chaque agent respecte des plafonds d'étapes, de sous-agents et de dépense par demande (`DA-30` ouverte).

## Contrôle des actions irréversibles

Tout outil classé **action irréversible** (signature, paiement, notification d'une décision) déclenche obligatoirement une étape de **validation humaine** dans le moteur de workflow de [Guichet et workflow](../building-blocks/registration-and-workflow/README.md), non contournable par l'agent IA (`IA-04`, `AGT-12`).
