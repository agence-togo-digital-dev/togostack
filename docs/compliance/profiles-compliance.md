# Conformité des profils et de la résilience

État : `Projet` · Mise à jour : `18/12/2026`

Chaque administration choisit un profil de déploiement unique (`Hébergé`, `Standard`, `Confidentiel` ou `Périphérie`) tout en offrant strictement les mêmes interfaces aux usagers et aux autres systèmes (`P1`, `DEP-01`, `DEP-02`).

| Volet vérifié | Obligations principales | Références |
|---|---|---|
| Affectation du profil | Critères appliqués dans l'ordre (données classifiées, connectivité, moyens d'exploitation, résidence) ; les données classifiées Secret imposent le profil `Confidentiel` | `PRF-01`, `PRF-02`, `MOD-07` |
| Cloisonnement et migration | Cloisonnement strict des instances partagées en profil `Hébergé` et portabilité des données, connaissances et agents IA lors d'un changement de profil | `REF-06`, `PRF-06`, `PRF-07`, `PRF-08` |
| Architecture embarquée | Déclaration de variante embarquée par brique, écriture locale protégée contre les coupures, caches de droits bornés, chiffrement et démarrage sur image signée | `EMB-01` à `EMB-15` |
| Classe de service et continuité | Classe `Critique`, `Importante` ou `Standard` déclarée dès la revue ; sauvegardes hors site chiffrées, tests de restauration et plan de continuité vérifié | `RES-01` à `RES-14`, `QUA-01` à `QUA-03` |
