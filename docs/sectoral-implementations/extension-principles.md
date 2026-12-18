# Principes d'extension sectorielle

`togostack-espaces-donnees` · `togostack-processus` · État : `Projet` · Mise à jour : `18/12/2026`

Un espace de données sectoriel assemble des briques du socle TOGOSTACK autour des référentiels, du format d'échange et des règles propres à un secteur : il adapte le socle sans constituer une pile technologique séparée.

| Principe | Règle applicable | Références |
|---|---|---|
| Héritage intégral du socle | Toute extension sectorielle (`togostack-ext-[secteur]`) hérite des exigences transversales et du contrat natif IA ; elle peut durcir ou compléter des exigences extensibles, jamais assouplir une exigence intangible | `CAD-06`, `ESP-02` |
| Traçabilité des écarts et ajouts | Toute extension cite chaque exigence transversale qu'elle durcit, complète ou remplace, ainsi que tout écart limité inscrit au registre des décisions | `PRO-25`, `PRI-05` |
| Portage ministériel | Le ministère chef de file propose l'extension, anime le groupe de travail sectoriel et associe les autorités du secteur ; l'ATD vérifie la conformité avant publication | `A3`, `B13`, `GOV-11` |
| Publication et versionnement | L'extension suit les six états du cycle de vie (`Proposition` à `Retirée`) et publie sa propre version en déclarant les versions exactes des spécifications dont elle dépend | `PRO-15`, `A3` |
| Indépendance du format d'échange | Les spécifications du socle restent neutres vis-à-vis des standards sectoriels ; chaque espace impose un format d'échange unique avec ses profils nationaux | `ESP-03`, `DA-01` |
