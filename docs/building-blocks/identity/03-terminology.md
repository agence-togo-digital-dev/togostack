# 3. Terminologie — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Dix termes ont un sens propre à cette brique ; les autres relèvent du glossaire commun, qui reste à écrire.

| Terme | Sens dans cette spécification |
|---|---|
| Usager | La personne au nom de qui une action est faite : agent public, citoyen ou utilisateur d'une organisation tierce |
| Acteur | Ce qui exécute l'action : l'usager lui-même, ou un agent IA qui agit pour lui |
| Système | Une brique ou une application qui appelle une autre brique sans intervention d'une personne |
| Agent IA | Un agent inscrit au registre des agents, avec un propriétaire, un périmètre et des outils déclarés |
| Jeton | La preuve d'identité signée et à durée limitée qu'un appelant présente à une brique |
| Jeton délégué | Un jeton qui nomme à la fois l'usager et l'agent IA qui agit pour lui |
| Délégation | L'acte par lequel un usager laisse un agent IA agir en son nom, dans un périmètre et pour une durée donnés |
| Niveau de garantie | Le degré de confiance dans l'authentification exprimé sur l'échelle faible, substantiel, élevé |
| Annuaire source | L'annuaire où le compte d'un agent public est créé et supprimé |
| Jeton lié | Un jeton rattaché à la clé ou au certificat de son détenteur, inutilisable par quelqu'un d'autre |

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
