# Conformité des agents IA

État : `Projet` · Mise à jour : `18/12/2026`

Un agent IA n'est mis en service qu'après son inscription au Registre des agents IA, l'application des garde-fous d'exécution du [Contrat natif IA](../ai-native/ai-native-contract.md) et la réussite de la campagne d'essais prévue par la [Sécurité, sûreté et supervision humaine de l'IA](../ai-native/human-oversight-and-safety.md).

| Étape de contrôle | Règles vérifiées | Références |
|---|---|---|
| Inscription et périmètre | Propriétaire identifié, outils déclarés, plafonds d'étapes, de sous-agents IA et de dépense fixés, classement en niveau de risque Faible, Moyen ou Élevé | `AGT-01`, `AGT-04`, `SUR-01` |
| Passage par la passerelle nationale | Tout appel à un modèle traverse la passerelle nationale (sauf dérogation en profil `Confidentiel`) ; aucune donnée publique de niveau Restreint n'est transmise hors cadre autorisé | `AGT-02`, `AGT-14`, `MOD-08` |
| Contrôles à l'exécution | Jeton délégué à portée bornée, séparation données/consignes, filtres d'entrée/données/sortie, validation humaine non contournable sur toute action irréversible | `IA-03`, `IA-04`, `AGT-08`, `AGT-12`, `SUR-02` à `SUR-07` |
| Homologation et réévaluation | Campagne d'essais réussie selon le niveau de risque ; évaluation dédiée par langue nationale pour les services vocaux ; réévaluation complète avant tout changement de modèle ou de consignes | `AGT-05`, `AGT-11`, `SUR-10` à `SUR-13` |
| Suivi et suspension | Six indicateurs suivis en continu ; suspension sans délai d'un agent IA à risque élevé en cas d'incident de sûreté | `SUR-14`, `SUR-15`, `SUR-16` |
