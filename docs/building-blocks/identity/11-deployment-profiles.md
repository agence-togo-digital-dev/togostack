# 11. Variantes par profil de déploiement — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Les interfaces sont les mêmes partout ; ce qui change, c'est l'endroit où l'authentification a lieu quand le réseau manque.

| Profil | Ce qui tourne sur place | Ce qui vient du niveau national | Hors connexion |
|---|---|---|---|
| Hébergé | Rien | Tout : comptes dans l'annuaire national, authentification, jetons | Pas de service |
| Standard | Annuaire de l'administration ; fournisseur d'identité local fédéré | e-ID, identité des tiers, jetons délégués vers les briques nationales | Accès aux briques locales maintenu |
| Confidentiel | Annuaire, fournisseur d'identité, délivrance des jetons délégués pour les agents locaux | Clés publiques du niveau national, registre des agents | Fonctionnement complet en local |
| Périphérie | Relais d'authentification avec les comptes du site | Tout le reste, dès que le réseau le permet | Accès local des comptes déjà connus, pour une durée bornée |

Variante embarquée. Sur un équipement de terrain, la brique se réduit à un relais qui garde les comptes autorisés sur ce site et vérifie les jetons avec les clés publiques mises en cache. Trois règles la bornent :

Un compte inconnu du relais ne peut pas s'authentifier hors connexion.

La durée d'accès hors connexion est plafonnée ; au-delà, une reconnexion est exigée.

Les événements de journal sont conservés sur place, puis transmis sans perte au retour du réseau.

Un retrait d'accès décidé pendant une coupure ne prend effet qu'à la reconnexion : c'est le risque résiduel de cette variante, et le plafond de durée est ce qui le limite. Le détail dépend de l'architecture embarquée B12, qui reste à écrire.

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
