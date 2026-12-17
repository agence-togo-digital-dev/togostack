# 12. Implémentation de référence — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Keycloak, l'Active Directory et l'e-ID couvrent l'authentification ; en revanche, la délégation à un agent IA repose aujourd'hui sur des fonctions de Keycloak qui ne sont pas encore stables. Cette section est informative.

| Composant | Rôle | Statut dans le cadre |
|---|---|---|
| Keycloak | Fournisseur d'identité, délivrance des jetons, fédération | Retenu |
| Active Directory | Annuaire source des agents publics | Retenu |
| e-ID | Source de l'identité des citoyens | Retenu |
| PKI gouv | Certificats des organisations tierces | Pressentie ; à confirmer |

Maturité de Keycloak, exigence par exigence, vérifiée sur ses pages publiques le 26 novembre 2026.

| Besoin | Exigences | État dans Keycloak | Source |
|---|---|---|---|
| OAuth 2.0, profil OAuth 2.1 , introspection, révocation | FR-20, FR-21 | Pris en charge | Spécifications implémentées, 26.6 |
| Échange de jeton standard | FR-13 | Pris en charge depuis la version 26.2, de mai 2025 | Annonce Keycloak 26.2 |
| Jeton qui nomme l'agent (champ act) | FR-14, FR-15 | En préversion dans la version 26.8.0, d'octobre 2026 | Annonce Keycloak 26.8.0 |
| Accès d'un agent à un serveur MCP au nom de l'usager, entre applications | Section 7 | Expérimental ; déconseillé en production ; un seul des deux rôles est implémenté | Guide Keycloak |
| Propagation de l'identité entre deux domaines de confiance | FR-22 | En préversion dans la 26.5 ; passage en version stable annoncé, non vérifié | Annonce Keycloak 26.5 |
| Chaîne de délégation à plusieurs niveaux | FR-17 | Non vérifié | — |
| Authentification par certificat client | FR-09 | A vérifier | — |
| Fédération avec un annuaire Active Directory | FR-01, FR-23 | A vérifier | — |
| Preuve de possession (DPoP) | FR-29 | À vérifier | — |
| Déconnexion en arrière-plan | FR-21 | À vérifier | — |

Ce que cela implique.

Les exigences FR-14 et FR-15, qui sont le cœur du « natif IA », dépendent d'une fonction en préversion. Elle convient à un pilote, pas encore à un service ouvert au public.

Le cadre v0.1 disait que Keycloak « documente la délégation d'identité pour les agents ». C'est exact, mais cette documentation porte sur une fonction expérimentale.

La version de Keycloak déployée au Togo est à relever dans l'état des lieux de l'existant (A8).

La spécification ne dépend pas de ce calendrier : elle décrit le comportement attendu, et tout produit qui respecte la RFC 8693 peut la satisfaire.

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
