# Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Groupe :** Identité et confiance · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` (rédigée le 26 novembre 2026 ; non validée) · **Disponibilité :** `Documentée`

## En bref

La brique Identité et délégation dit qui agit dans la TOGOSTACK, personne, système ou agent IA, et permet à un agent IA d'agir au nom d'un usager sans jamais dépasser ses droits.

| Rubrique | Valeur |
|---|---|
| Identifiant | `togostack-bb-identite` |
| Version source | `v0.1` (`0.1.0`) |
| État selon A3 | `Projet` |
| Disponibilité | `Documentée` (13 chapitres conformes au gabarit B4) |
| Classe de service | `Critique` (`CFR-01`) |
| Spécifications héritées | `togostack-cfr` `0.1.0`, `togostack-cfr-ia` `0.1.0` |
| Équivalent GovStack | [Identity](https://specs.govstack.global/identity) (authentification et fédération ; l'identité fondamentale relève de l'`e-ID`) |
| Dépendances attestées | [Registre des agents](../agent-registry/README.md), [Habilitation des tiers](../third-party-accreditation/README.md), [Médiateur d'échange](../information-mediator/README.md), annuaires des administrations et `e-ID` (ANID) |

## Chapitres de la spécification

1. [Description](01-description.md)
2. [Historique des versions](02-version-history.md)
3. [Terminologie](03-terminology.md)
4. [Fonctions clés (`KF1`–`KF8`)](04-key-functionalities.md)
5. [Exigences fonctionnelles (`FR-01`–`FR-30`)](05-functional-requirements.md)
6. [Interfaces de service](06-service-apis.md)
7. [Interfaces pour les agents IA](07-agent-interfaces.md)
8. [Exigences transversales spécifiques (`CFR-01`–`CFR-07`)](08-cross-cutting-requirements.md)
9. [Structures de données](09-data-structures.md)
10. [Enchaînements](10-workflows.md)
11. [Variantes par profil de déploiement](11-deployment-profiles.md)
12. [Implémentation de référence (informative)](12-reference-implementation.md)
13. [Tests et ressources (`T-01`–`T-12`, points ouverts, sources)](13-tests-and-resources.md)
