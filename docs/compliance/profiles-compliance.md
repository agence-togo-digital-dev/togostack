# Conformité des profils (F3)

> **Livrable :** `F3` (Suites de tests par profil) · **Exigences associées :** `DEP-01` à `DEP-08`, `B1 § 5` · **Disponibilité :** `Partielle`

## En bref

La conformité d'une installation complète est vérifiée selon son profil de déploiement (`Hébergé`, `Standard`, `Confidentiel`, `Périphérie`) afin de prouver le cloisonnement, l'invariance des interfaces (`DEP-02`), la continuité hors connexion (`QUA-05`, `DEP-08`) et la non-fuite des données classifiées (`DEP-06`).

## Essais de réception attestés (`B1 § 5`)

| Profil | Scénario d'essai de réception proposé (`B1 § 5`) |
|---|---|
| **Hébergé** | Tenter de lire le dossier d'une autre commune avec un compte valide : aucune divulgation |
| **Standard** | Couper la liaison centrale : consultation locale autorisée maintenue et échanges distants mis en attente |
| **Confidentiel** | Vérifier qu'aucune donnée classifiée ne quitte le périmètre (journaux et appels de modèles inclus) |
| **Périphérie** | Saisir hors connexion, interrompre la synchronisation puis reprendre : absence de perte, de conflit silencieux et de double effet |

La suite automatisée `F3` et les critères de la variante embarquée (`DA-32`) restent **À venir**.

![Suites de tests par profil F3 à venir](assets/coming-soon.svg)
