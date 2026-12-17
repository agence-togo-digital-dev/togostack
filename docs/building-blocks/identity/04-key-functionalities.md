# 4. Fonctions clés — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

La brique offre huit capacités ; la cinquième, la délégation à un agent IA, est celle qui n'existe dans aucune spécification GovStack.

| Réf. | Fonction clé | Valeur | Acteurs | Limite |
|---|---|---|---|---|
| KF1 | Authentifier les agents publics | Un seul compte par agent, celui de son administration | Agents publics, DSI | Ne crée pas les comptes : l'annuaire source le fait |
| KF2 | Authentifier les citoyens | Le citoyen utilise son e-ID, sans nouveau compte | Citoyens | Ne vérifie pas l'état civil : l'e-ID le fait |
| KF3 | Identifier les organisations tierces | Un acteur privé habilité et ses utilisateurs sont reconnus partout | Cliniques, éditeurs, leurs utilisateurs | N'habilite pas : la brique Habilitation le fait |
| KF4 | Identifier les systèmes et les agents IA | Chaque brique et chaque agent a une identité propre, sans secret partagé | Exploitants, concepteurs d'agents | Ne tient pas le registre des agents |
| KF5 | Déléguer à un agent IA | L'agent agit au nom de l'usager, avec au plus ses droits, et cela se voit dans chaque trace | Usagers, agents IA | Ne décide pas des droits fins sur un objet |
| KF6 | Fédérer et connecter une seule fois | L'usager s'authentifie une fois pour toutes les briques | Tous | — |
| KF7 | Suivre le cycle de vie des comptes | Un départ ou une mutation retire les accès sans démarche manuelle | DSI, ressources humaines | Dépend de la tenue de l'annuaire source |
| KF8 | Journaliser et prouver | On peut établir après coup qui s'est connecté et qui a agi pour qui | Régulateur, ANCy, auditeurs | Ne journalise pas les actions métier : chaque brique le fait |

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
