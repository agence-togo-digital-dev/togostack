# 9. Structures de données — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Sept objets suffisent à décrire ce que la brique connaît ; elle ne stocke aucune donnée métier.

| Objet | Champs obligatoires | Règle |
|---|---|---|
| Personne | Identifiant stable, population, rattachement, annuaire source | L'identifiant ne change pas quand la personne change de poste |
| Organisation | Identifiant, type (administration ou tiers), état de l'habilitation | Pour un tiers, l'état vient de la brique Habilitation |
| Système | Identifiant, propriétaire, mode d'authentification | Un système, une identité |
| Agent IA | Identifiant au registre, propriétaire, périmètre, état | Le périmètre est lu au registre, jamais copié durablement |
| Délégation | Usager, agent, brique destinataire, droits, début, fin, délégation parente, type (de session ou explicite) | La fin est toujours renseignée |
| Session | Usager, niveau de garantie, début, dernière activité | Close à la déconnexion ou à l'échéance |
| Événement de journal | Heure, type, usager, acteur, destinataire, résultat | Jamais modifié ni supprimé avant l'échéance |

Les attributs d'état civil d'un citoyen ne sont pas stockés : ils sont lus auprès de l'e-ID à chaque authentification.

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
