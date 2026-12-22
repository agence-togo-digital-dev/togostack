# Gestion du contexte, délégation et contrôle des actions

`togostack-interoperabilite` · `togostack-cfr-ia` · `togostack-surete-ia` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Un agent IA n'agit jamais avec une autorité propre. Lorsqu'il sert un citoyen ou un agent public, il agit sous une identité déléguée et bornée dans le temps, appelée de bout en bout à travers les API, le médiateur d'échange et la passerelle nationale de modèles, avec séparation stricte entre données lues et consignes.

## Jeton délégué et chaîne de délégation

La délégation d'identité suit le mécanisme d'échange de jeton standard décrit dans l'[Architecture d'interopérabilité](../architecture/interoperability.md) et la brique [Identité](../building-blocks/identity/README.md).

| Mécanisme | Rôle dans la TOGOSTACK | Références |
|---|---|---|
| Échange de jeton délégué | La brique Identité émet, sur le protocole RFC 8693, un jeton à portée limitée nommant l'usager dans `sub` et l'agent IA dans `act`, pour une démarche et une durée bornées | `IA-03`, `INT-12`, `IDN-AGT-02`, `Identité § 8.5` |
| Chaîne de délégation | En cas d'appel d'un sous-agent IA, la chaîne complète des identités est conservée dans le jeton ; les droits résultants ne dépassent jamais le niveau de garantie de la session de l'usager | `AGT-03`, `IDN-AGT-03` |
| Mandat et représentation | Un mandat relie un mandant et un mandataire pour une démarche et une durée ; le jeton distingue la personne représentée et celle qui agit | `IDN-MAN-01`, `IDN-MAN-05` |
| Preuve de possession | Le jeton présenté est lié cryptographiquement au certificat client de l'agent IA (TLS mutuel RFC 8705) ou par DPoP (RFC 9449) | `IA-12`, `IDN-EXT-01`, `IDN-AGT-01` |
| Révocation par l'usager | Le mandant peut révoquer un mandat à tout moment et l'usager peut consulter l'historique de ses connexions | `IDN-MAN-04`, `IDN-EXT-22` |

## Métadonnées de provenance et séparation données/consignes

Les exigences du [Contrat natif IA](ai-native-contract.md) et de la [Sécurité et sûreté de l'IA](human-oversight-and-safety.md) protègent les agents IA contre les réponses sans source et contre le détournement par injection de consignes.

| Protection | Fonctionnement à l'exécution | Références |
|---|---|---|
| Contexte de provenance | Chaque donnée renvoyée par une brique à un agent IA indique son système source, sa date de mise à jour, son niveau de classification et sa durée de validité | `IA-06`, `MOD-12` |
| Connaissance validée | Un agent IA ne s'appuie que sur une connaissance validée par le responsable données du producteur et dont la validité n'est pas échue | `AGT-05`, `AGT-07`, `MOD-11`, `MOD-13` |
| Séparation données et consignes | Tout document, courriel, champ saisi par un usager ou résultat d'outil lu par un agent IA est marqué et traité comme une donnée, jamais comme une consigne exécutable | `IA-11`, `AGT-08`, `SUR-04` |
| Filtrage en trois points | La passerelle nationale, le registre des agents IA et le moteur de workflow vérifient l'entrée utilisateur, les documents lus et la sortie avant action | `SUR-02`, `SUR-05`, `SUR-06`, `SUR-07` |

## Limitation de débit et plafonds d'exécution

Afin de prévenir les boucles d'appels en cascade et la consommation incontrôlée de ressources, deux verrous techniques s'appliquent dès la couche d'exécution :

| Verrou | Effet | Références |
|---|---|---|
| Limitation de débit par agent IA | Les connecteurs MCP et les API appliquent un plafond de requêtes par agent IA et par usager | `IA-07` |
| Plafonds par demande | Le Registre des agents IA fixe pour chaque agent IA un nombre maximal d'étapes, de sous-agents IA et un plafond de dépense par demande ; les valeurs par défaut restent à arrêter (`DA-30`) | `AGT-04`, `SUR-08` |
| Passage obligatoire par la passerelle | Tout appel d'un agent IA à un modèle traverse la passerelle nationale de modèles et d'outils, sauf dérogation en profil Confidentiel | `AGT-02`, `AGT-06`, `AGT-14` |
