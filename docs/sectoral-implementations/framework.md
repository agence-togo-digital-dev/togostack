# Cadre des espaces sectoriels

![Spécification détaillée en préparation](assets/coming-soon.svg)

## Ce qu'est un espace sectoriel

Un espace sectoriel est un environnement sécurisé porté par le ministère chef de file, où des acteurs certifiés (publics ou privés) accèdent à trois catégories de contenus sous des régimes distincts :

| Contenu | Exemple en santé (`DA-01`, `DA-21`) | Régime d'accès |
|---|---|---|
| **Référentiels** | Annuaires des professionnels et établissements, terminologies | **Large** : tout acteur certifié |
| **Services partagés** | Dossier de santé partagé | **Strict** : professionnel identifié, avec accord du patient |
| **Données pour l'analyse** | Données pseudonymisées pour le pilotage et la recherche | **Très strict** : traitement dans l'espace, sans extraction |

Les acteurs extérieurs à l'administration accèdent exclusivement par le **point d'accès des tiers** (`ARC-04`, `ARC-11`, `DA-02`), sur réseau dédié en VPN ou SD-WAN avec authentification TLS mutuelle, après habilitation par [Habilitation des tiers](../building-blocks/third-party-accreditation/README.md). Les agents IA d'un acteur tiers sont habilités avec leur organisation et limités à cet espace (`AGT-10`).

La spécification détaillée du cadre des espaces sectoriels reste **à venir**.
