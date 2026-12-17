# 1. Description — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

La brique Identité et délégation dit qui agit dans la TOGOSTACK, personne, système ou agent IA, et permet à un agent IA d'agir au nom d'un usager sans jamais dépasser ses droits.

| Rubrique | Valeur |
|---|---|
| Identifiant | togostack-bb-identite |
| Version | 0.1.0 |
| État | Projet |
| Classe de service | Critique |
| Spécifications héritées | togostack-cfr 0.1.0, togostack-cfr-ia 0.1.0 |
| Équivalent GovStack | Identity, pour l'authentification et la fédération ; l'identité fondamentale relève de l'e-ID |
| Rédigée le | 26 novembre 2026, en autonomie ; non validée |

Ce que fait la brique. Elle authentifie quatre populations et délivre à chacune des jetons que toutes les autres briques acceptent.

| Population | Exemple | Source de l'identité |
|---|---|---|
| Agents publics | Un chef de service d'un ministère | Annuaire de son administration, ou annuaire national pour les administrations qui n'en ont pas |
| Citoyens | Une personne qui dépose une demande au guichet | e-ID |
| Organisations tierces | Une clinique privée, un éditeur de logiciel | Habilitation délivrée par la brique Habilitation des tiers |
| Systèmes et agents IA | Une brique, une application métier, un agent inscrit au registre | La brique elle-même, sur déclaration |

Ce qu'elle ne fait pas.

Elle ne décide pas de ce qu'un usager a le droit de faire sur un objet donné : c'est togostack-bb-autorisations, et chaque brique pour ses propres données.

Elle n'enrôle ni ne certifie les organisations tierces : c'est togostack-bb-habilitation.

Elle ne recueille pas le consentement et ne signe pas les actes.

Elle ne tient pas le registre des personnes : l'e-ID reste la source de l'identité des citoyens ; •         l'enrôlement et l'identifiant unique relèvent de l'e-ID et de l'ANID.

Elle ne traite pas, dans cette version, la représentation d'une personne par une autre (parent, mandataire d'une entreprise).

Dépendances. Registre des agents, pour connaître le périmètre déclaré d'un agent. Habilitation des tiers, pour savoir si une organisation est admise. Médiateur d'échange, pour transporter le jeton d'un usager entre deux administrations. Annuaires des administrations et e-ID, comme sources d'identité ; leur articulation avec la brique est à convenir avec leurs opérateurs, dont l'ANID.

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
