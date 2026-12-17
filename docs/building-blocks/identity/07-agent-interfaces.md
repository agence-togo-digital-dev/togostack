# 7. Interfaces pour les agents IA — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

La brique joue deux rôles vis-à-vis des agents : elle est le serveur d'autorisation de tous les connecteurs MCP de la stack, et elle expose elle-même un connecteur réduit à trois outils de lecture ou de retrait.

Serveur d'autorisation des connecteurs. Tout connecteur MCP d'une autre brique déclare cette brique comme son serveur d'autorisation et n'accepte que les jetons qu'elle a signés. Un agent obtient donc son jeton délégué ici, puis le présente au connecteur visé. Chaque connecteur publie ses métadonnées de ressource protégée (RFC 9728), et l'agent demande un jeton dont le destinataire est ce connecteur (RFC 8707).

Outils du connecteur de la brique.

| Outil | Objet | Effet | Droits requis |
|---|---|---|---|
| qui_suis_je | Renvoie l'usager, l'agent, le périmètre et l'échéance du jeton présenté | Lecture | Tout jeton valide |
| lister_delegations | Renvoie les délégations en cours de l'usager | Lecture | Jeton de l'usager ou jeton délégué |
| retirer_delegation | Met fin à une délégation de l'usager | Écriture | Jeton de l'usager seulement |

Fonctions fermées aux agents. Créer ou modifier un compte, attribuer un rôle, déclarer un système, modifier une fédération : aucune de ces fonctions n'est exposée par le connecteur. Elles restent réservées aux administrateurs, par l'interface ordinaire et avec un second facteur.

La brique n'héberge aucun agent : elle ne publie pas de carte A2A, et l'exigence IA-10 est sans objet.

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
