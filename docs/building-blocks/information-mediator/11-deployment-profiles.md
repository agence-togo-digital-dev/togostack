# 11. Variantes par profil de déploiement — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

| Profil | Proposition de comportement |
|---|---|
| Hébergé | Point d'échange mutualisé avec séparation logique des identités, droits et traces de chaque membre |
| Standard | Point d'échange local ou mutualisé selon besoins ; contrôle et exploitation documentés |
| Confidentiel | Domaine et point d'échange adaptés à la classification ; restrictions de visibilité, supervision et accès à valider |
| Périphérie | Pas de contournement de la confiance ; échanges différés au retour de la connectivité si la démarche l'autorise |

Variante embarquée : aucun serveur de médiation embarqué n'est imposé dans cette version. Un adaptateur local peut mettre en attente des demandes métier de façon protégée, sans prétendre qu'elles sont déjà exécutées ; les écritures sont réconciliées selon le contrat du fournisseur. Les profils restent à valider dans B7/B12.

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
