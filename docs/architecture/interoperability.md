# Architecture d'interopérabilité (B3)

![Spécification en préparation](assets/coming-soon.svg)

> **Livrable :** B3 du catalogue · **Version source :** `Non renseignée` · **État A3 :** `Non renseigné` · **Disponibilité :** `À venir`

## À venir

La spécification dédiée de l'architecture d'interopérabilité (**B3**) est en attente de rédaction. Elle doit préciser les conventions communes de raccordement entre :

- le **RSIA** (implémentation de référence du [Médiateur d'échange](../building-blocks/information-mediator/README.md)) pour les échanges entre administrations (`ARC-03`) ;
- le protocole **MCP** pour l'appel des outils des briques par les agents IA (`IA-01`, `IA-13`) ;
- le protocole **A2A** pour les échanges entre agents IA (`IA-10`, `IA-13`) ;
- la propagation du jeton d'usager et du jeton délégué à travers le médiateur (`SEC-03`, `IA-03`, point ouvert de `A8` et `togostack-bb-identite`).

## Éléments déjà attestés dans d'autres livrables

En attendant la publication de B3, les règles applicables figurent dans :

- [Architecture de référence (B1)](reference-architecture.md) (voies d'accès et contrats producteur/consommateur) ;
- [Exigences transversales (B5)](cross-cutting-requirements.md) (`ARC-01` à `ARC-13`) ;
- [Médiateur d'échange](../building-blocks/information-mediator/README.md) (`togostack-bb-mediateur`) ;
- [Identité et délégation](../building-blocks/identity/README.md) (`togostack-bb-identite`, `RFC 8693` et points ouverts sur la traversée du RSIA) ;
- [Protocoles MCP et A2A](../ai-native/protocols-mcp-a2a.md).

[Retour à la rubrique Architecture](README.md)
