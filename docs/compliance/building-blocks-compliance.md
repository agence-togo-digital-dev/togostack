# Conformité des briques

État : `Projet` · Mise à jour : `18/12/2026`

Une brique de la TOGOSTACK prouve sa conformité en satisfaisant ses exigences fonctionnelles, les exigences transversales dont elle hérite et le contrat natif IA, vérifiés par les tests publics publiés avec sa spécification.

| Condition de conformité | Règle applicable | Références |
|---|---|---|
| Dossier complet en sept pièces | Spécification, contrat d'interface, descripteur pour les agents IA, schémas de données, tests, implémentation de référence et guide d'intégration | `CAD-09`, `B4` |
| Gabarit à treize sections | Respect strict de l'ordre des treize sections sans produit nommé hors de la section 12 | `CAD-08`, `ARC-06` |
| Héritage transversal et contrat IA | Aucune répétition du corpus transversal ; seules les extensions ou remplacements autorisés sont inscrits à la section 8 ; aucune exigence intangible affaiblie | `CAD-04`, `CAD-05`, `CAD-06` |
| Preuve par les tests | Chaque exigence obligatoire de niveau `DOIT` ou `NE DOIT PAS` est reliée à au moins un test ou une preuve vérifiable avant le passage à l'état `Candidate` | `PRO-10`, `CAD-12` |
| Désignation d'une implémentation de référence | Mesure documentée de couverture exigence par exigence sur banc d'essai ou dans la pièce 6 du dossier de brique | `EXI-03`, `REF-07`, `GOV-12` |

Les deux premières spécifications de briques publiées en version de projet (`Identité et délégation` et `Médiateur d'échange`) disposent déjà de leurs jeux de tests documentés, détaillés dans les [Spécifications des tests](test-specifications.md).
