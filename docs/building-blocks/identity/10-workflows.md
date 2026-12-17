# 10. Enchaînements — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Quatre parcours nominaux et quatre cas d'échec montrent la brique en action.

A. Un agent public lance un agent IA qui lit un document.

L'agent public s'authentifie auprès de l'annuaire de son administration, avec un second facteur si le document est sensible.

Il reçoit un jeton pour le bureau de travail et y lance l'assistant de courrier.

La plateforme d'agents présente à la brique le jeton de l'usager et l'identité de l'assistant.

La brique vérifie au registre que l'assistant est actif et que la GED est dans son périmètre.

Elle délivre un jeton délégué, valable pour la GED seule et pour une durée courte, qui nomme l'usager et l'assistant.

L'assistant appelle le connecteur MCP de la GED avec ce jeton.

La GED vérifie la signature sans appeler le niveau central, applique ses droits sur l'usager et répond.

La GED et la brique journalisent chacune l'usager et l'assistant.

B. Un citoyen dépose une demande au guichet.

Le guichet renvoie le citoyen vers la brique, qui le renvoie vers l'e-ID.

Le citoyen s'authentifie auprès de l'e-ID.

La brique reçoit la preuve, inscrit le niveau de garantie et ne retient que les attributs nécessaires à la démarche.

Elle délivre au guichet un jeton au nom du citoyen.

C. Le logiciel d'une clinique privée verse une information au dossier de santé.

Le logiciel se connecte par le réseau dédié et présente son certificat client.

La brique vérifie le certificat et l'état de l'habilitation de la clinique.

Le médecin s'authentifie ; son jeton porte son identité et celle de la clinique, et il est lié au certificat.

Le logiciel appelle le dépôt de santé, qui applique ses droits et le consentement du patient.

D. Un agent public fait une démarche pour un usager présent au guichet.

1.   	L'usager se présente au guichet et donne son accord, que l'agent public enregistre.

2.   	L'agent public, authentifié par son propre compte, ouvre la démarche au nom de l'usager, identifié par son e-ID quand il en a un.

3.   	Le jeton porte l'identité de l'agent public ; la démarche enregistre l'usager comme bénéficiaire et l'agent public comme acteur.

Cas d'échec.

| Situation | Comportement attendu | Reprise |
|---|---|---|
| Un agent IA demande une brique hors de son périmètre | Refus du jeton délégué, journalisé ; l'usager est informé de la raison | L'usager fait l'action lui-même, ou le propriétaire de l'agent demande l'extension du périmètre |
| Le niveau national est injoignable | En profil Standard, les agents publics continuent d'accéder à leurs briques locales ; les appels vers les briques nationales échouent proprement | Au retour du réseau, les sessions en cours reprennent sans nouvelle authentification si elles ne sont pas échues |
| L'habilitation d'une clinique est retirée pendant une session | Plus aucun jeton n'est délivré ; les jetons en cours sont refusés dès la vérification suivante par introspection, et au plus tard à leur échéance | Nouvelle habilitation, par la brique Habilitation des tiers |
| L'usager se déconnecte pendant qu'un agent IA travaille pour lui | Les délégations liées à la session sont retirées ; une tâche longue ne continue que sous sa délégation explicite (FR-28) | L'usager voit la tâche dans ses délégations en cours et peut la retirer |

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
