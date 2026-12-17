# Cadre des espaces sectoriels (B13 / Famille J)

![Spécification détaillée B13 en préparation](assets/coming-soon.svg)

> **Livrables :** `B13` (Espaces de données sectoriels), `J3` (Programme des secteurs), `F10` (Certification des acteurs tiers), `H9` (Convention type d'accès) · **Disponibilité :** `Partielle`

## Ce qu'est un espace sectoriel (`Catalogue v0.2`)

Un espace sectoriel est un environnement sécurisé porté par le ministère chef de file, où des acteurs certifiés (publics ou privés) accèdent à trois catégories de contenus sous des régimes distincts :

| Contenu | Exemple en santé | Régime d'accès |
|---|---|---|
| **Référentiels** | Annuaires des professionnels et des établissements, terminologies | **Large** : tout acteur certifié |
| **Services partagés** | Dossier de santé partagé | **Strict** : professionnel identifié, avec accord du patient |
| **Données pour l'analyse** | Données pseudonymisées pour le pilotage et la recherche | **Très strict** : traitement dans l'espace, sans extraction |

Les acteurs extérieurs à l'administration accèdent exclusivement par le **point d'accès des tiers** (`ARC-04`, `ARC-11`, `DA-02`), sur réseau dédié en VPN ou SD-WAN avec authentification TLS mutuelle, après habilitation par `togostack-bb-habilitation` et signature de la convention sectorielle (`H9`). Les agents IA d'un acteur tiers sont habilités avec leur organisation et limités à cet espace (`AGT-10`).

La spécification détaillée **`B13`** (modèle détaillé des rôles, régimes d'accès et règles d'agents externes) reste **À venir**.
