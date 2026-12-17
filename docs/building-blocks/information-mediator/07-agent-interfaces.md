# 7. Interfaces pour les agents IA — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Partielle`

Le médiateur n'est pas un agent et n'a pas à publier de carte A2A. Le connecteur MCP, si requis par le contrat natif IA, expose uniquement des opérations de découverte filtrées et non des fonctions d'administration. Proposition de descripteur : discover_services (lecture des services visibles), get_service_contract (lecture d'un contrat autorisé). Les appels métier effectués par un agent passent par les outils du BB fournisseur, via le chemin d'échange requis. Le contexte délégué est vérifié selon togostack-bb-identite. Aucune autorisation générique de relayer une URL arbitraire, de créer des droits ou de révoquer un membre n'est accordée à un agent. La décision de fournir un connecteur dédié ou de réutiliser celui du catalogue reste ouverte.

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
