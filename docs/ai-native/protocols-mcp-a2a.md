# Protocoles MCP et A2A

`togostack-interoperabilite` · `togostack-cfr-ia` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Dans la TOGOSTACK, toute fonction ouverte aux agents IA passe par deux protocoles ouverts : MCP (*Model Context Protocol*) entre un agent IA et les outils d'une brique ou d'une application, et A2A (*Agent2Agent*) entre deux agents IA. Aucun de ces protocoles ne crée de voie de contournement par rapport aux interfaces ordinaires et aux vérifications de droits.

## Un connecteur MCP unique par brique

L'exigence `IA-01` du [Contrat natif IA](ai-native-contract.md) et la section 6 de l'[Architecture d'interopérabilité](../architecture/interoperability.md) fixent les règles communes d'exposition des outils aux agents IA.

| Règle | Ce qu'elle impose | Référence |
|---|---|---|
| Connecteur unique | Chaque brique expose ses fonctions aux agents IA par un seul connecteur MCP, publié au catalogue et inscrit dans la troisième pièce de son dossier | `IA-01`, `INT-13` |
| Dérivation depuis l'API | Le connecteur MCP appelle l'interface de programmation (API) REST de référence et n'ajoute ni règle métier ni droit propre | `B1`, `INT-13` |
| Description et classification des effets | Chaque outil est décrit en français (objet, paramètres, retour) et classé en lecture, écriture ou action irréversible | `IA-02` |
| Métadonnées d'autorisation | Le connecteur publie ses métadonnées de ressource protégée conformément à la norme RFC 9728 | `IA-01` |
| Rejet des appels non authentifiés | Tout appel sans jeton valide est rejeté ; l'usage d'un compte de service technique pour agir au nom d'un usager est exclu | `IA-03`, `SEC-03` |
| Maintien de l'interface ordinaire | Toute fonction offerte à un agent IA reste disponible à travers l'interface ordinaire utilisée par une personne | `IA-08` |
| Liste des fonctions fermées | Chaque spécification de brique recense dans sa section 7 les fonctions interdites aux agents IA | Gabarit section 7 |

## Coopération entre agents IA par A2A

Lorsqu'une brique héberge un agent IA susceptible d'être sollicité par un autre agent IA, la coopération passe par une carte d'agent IA A2A (`IA-10`, `INT-15`, `INT-16`).

| Exigence | Ce qu'elle impose | Référence |
|---|---|---|
| Carte signée et publiée | La carte d'agent IA A2A est publiée à un emplacement connu et signée par le détenteur de la brique, sauf pour les briques sans agent IA interne | `IA-10`, `INT-15` |
| Inscription préalable au registre | Un agent IA externe ou interne n'est reconnu que s'il est inscrit au Registre des agents IA avec son propriétaire, son périmètre et ses outils | `AGT-01`, `INT-16` |
| Enregistrement des tâches longues | Les appels déclenchant une tâche asynchrone renvoient un identifiant de tâche et respectent la conservation des droits du demandeur | `B3`, `IDN-AGT-02` |
| Sous-agents IA encadrés | Un sous-agent IA lancé par un autre agent IA ne reçoit jamais plus de droits que l'agent IA qui le délègue ni au-delà du niveau de garantie de la session | `AGT-03`, `IDN-AGT-03` |

## Recensement des acteurs tiers

Un agent IA exploité par une organisation tierce dans un espace de données sectoriel est inscrit au Registre des agents IA, rattaché à l'organisation habilitée et limité aux services et données ouverts à cet espace (`AGT-10`, `ESP-14`). Les deux versions de travail de référence ([Contrat natif IA](ai-native-contract.md) et [Architecture d'interopérabilité](../architecture/interoperability.md)) fixent l'acte de publication comme support des numéros de version retenus pour MCP et A2A (`IA-13`).
