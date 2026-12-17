# Protocoles MCP et A2A

> **Exigences associées :** `togostack-cfr-ia#IA-01`, `IA-02`, `IA-10`, `IA-13` · **État A3 :** `Projet` · **Disponibilité :** `Partielle` (règles posées dans B6 et Identité § 7 ; profil détaillé B3 à venir)

## En bref

La TOGOSTACK retient deux protocoles ouverts complémentaires : **MCP (*Model Context Protocol*)** pour l'appel des outils d'une brique par un agent IA, et **A2A (*Agent2Agent*)** pour l'échange entre agents IA. L'acte de publication (`H2`) désigne les versions applicables (et, le cas échéant, un protocole successeur) selon `IA-13`.

## Connecteurs MCP par brique

- **Un connecteur unique par brique (`IA-01`)** : publié au catalogue pour couvrir les fonctions ouvertes aux agents IA.
- **Description en français et classification des effets (`IA-02`)** : chaque outil déclare son objet, ses paramètres et son effet (`lecture`, `écriture` ou `action irréversible`).
- **Fonctions fermées aux agents** : chaque spécification de brique liste explicitement en section 7 les opérations interdites aux agents IA (par exemple : création de comptes ou attribution de rôles dans [Identité et délégation](../building-blocks/identity/07-agent-interfaces.md), administration du [Médiateur d'échange](../building-blocks/information-mediator/07-agent-interfaces.md)).
- **Autorisation et découverte des ressources** : d'après [Identité et délégation (§ 6 et § 7)](../building-blocks/identity/07-agent-interfaces.md), chaque connecteur MCP publie ses métadonnées de ressource protégée (`RFC 9728`) et désigne `togostack-bb-identite` comme serveur d'autorisation (`RFC 8707`).

La conception industrielle des connecteurs relève de la brique [Concepteur d'agents et de serveurs MCP](../building-blocks/agent-builder/README.md).

## Cartes d'agents A2A

- **Publication signée (`IA-10`)** : toute brique qui héberge un agent IA publie sa carte d'agent A2A signée afin que d'autres agents IA puissent l'appeler de manière vérifiable.
- **Pas de carte A2A sans agent hébergé** : une brique qui n'héberge aucun agent IA (comme `togostack-bb-identite` ou `togostack-bb-mediateur`) déclare `IA-10` sans objet.
- **Recensement** : les cartes et périmètres sont enregistrés dans le [Registre des agents](../building-blocks/agent-registry/README.md).

## Routage vers les modèles

Tout appel à un modèle d'IA passe par la [Passerelle de modèles et d'outils](../building-blocks/ai-gateway/README.md) (`AGT-02`), garantissant le remplacement du modèle sans modification de l'agent (`AGT-06`).
