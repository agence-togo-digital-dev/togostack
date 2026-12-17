# 13. Tests et ressources — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

## Plan de tests de conformité (`§ 10.2`)

| Test | Scénario / preuve attendue | Références |
|---|---|---|
| T-01 | Un administrateur local ne peut agir hors périmètre ; compte désactivé refusé. | FR-01,03,04 |
| T-02 | Inscription validée d'un membre puis d'une application ; refus d'une inscription non validée. | FR-02,05,06 |
| T-03 | Contrat valide publié ; désactivation d'une opération effective. | FR-07,08 |
| T-04 | Avant accord : refus ; après accord : accès ; retrait : refus ; référence d'accord contrôlable. | FR-09–11,15 |
| T-05 | Révocation testée avec délai mesuré ; configuration périmée refusée. | FR-12,40 |
| T-06 | Appel adressé au bon fournisseur ; contenu métier et résultat préservés. | FR-13,16 |
| T-07 | Certificat ou identité technique invalide : échange refusé. | FR-14 |
| T-08 | Simulation d'un délai dépassé et d'une réponse métier en erreur : distinction et corrélation correctes. | FR-17, CR-02 |
| T-09 | Contexte d'usager/délégation valide transmis ; contexte falsifié rejeté. | FR-18 |
| T-10 | Tiers non habilité et tentative de chemin direct refusés. | FR-19 |
| T-11 | Découverte filtrée, distinction publié/autorisé et récupération du contrat ; vue intégrateur. | FR-20–23 |
| T-12 | Publication et souscription autorisées ; accès non autorisé refusé ; schéma invalide rejeté si profil événementiel. | FR-24,25,28 |
| T-13 | Abonné indisponible puis rétabli ; statut, identifiant, traces et politique de reprise vérifiables. | FR-26–29 |
| T-14 | Requête et réponse corrélées ; preuve signée et horodatée vérifiable, altération détectée. | FR-30,31 |
| T-15 | Modification administrative réussie/échouée tracée ; accès aux preuves restreint ; conservation vérifiée. | FR-32–34, CR-05 |
| T-16 | Métriques d'échange et de santé disponibles ; cloisonnement des vues ; absence de contenu métier. | FR-35–37, CR-04 |
| T-17 | Essai de charge, panne et reprise selon objectifs approuvés ; prérequis et stratégie documentés. | FR-38–40, CR-06 |
| T-18 | Revue des contrats et formats ; distinction synchrone/asynchrone, callbacks documentés. | CR-01,03 |

Le profil événementiel est évalué séparément. Toute exigence DOIT applicable doit être satisfaite pour une déclaration de conformité intégrale à ce projet de spécification ; les règles officielles de certification restent celles à définir dans F1/F2. Aucun test n'a été exécuté. Les scénarios utilisent des administrations, identités, certificats et jeux de données fictifs, dans le bac à sable isolé de la production.

## Matrice d'alignement GovStack–TogoStack (`§ 10.3`)

| Référence amont | Traitement | Justification / références nationales |
|---|---|---|
| §2 Description | Adaptée | Passage interadministrations obligatoire ; accès des tiers distinct |
| §4 Fonctions | Reprises | KF-01 à KF-06 |
| §5 Exigences transversales | Héritées et précisées | CFR commun ; CR-01 à CR-06 |
| §6.1 Administration | Reprise / adaptation | FR-01 à FR-04 ; identité nationale |
| §6.2 Enregistrement | Reprise / extension | FR-05 à FR-12 ; décisions et conventions |
| §6.3 Accès | Reprise / extension | FR-13 à FR-19 ; identité déléguée et tiers |
| §6.4 Annuaire | Renforcement proposé | FR-20 à FR-23 ; découverte et contrat obligatoires |
| §6.5 Pub/Sub (repère thématique) | Reprise avec profil conditionnel | FR-24 à FR-29 ; pas obligatoire en base |
| Journalisation | Reprise / extension | FR-30 à FR-34 ; protection des preuves |
| Supervision et capacité | Reprise / extension | FR-35 à FR-40 ; continuité de confiance |
| §7–8 Données et interfaces | Adaptées | Modèle logique et référence aux contrats amont |
| §9–10 Workflows et ressources | Contextualisés | Parcours national, profils, tests, référence RSIA |

Note : la page amont consultée comporte un chevauchement de numérotation autour de Pub/Sub et journalisation. Les intitulés fonctionnels prévalent dans cette matrice de travail. Une traçabilité atomique vers un commit amont figé devra compléter la matrice avant publication.

## Points ouverts avant passage en version candidate (`§ 10.4`)

- Confirmer le choix éditorial : adoption amont avec complément national ou spécification dérivée ; valider les dix chapitres par rapport au gabarit TogoStack à treize sections.

- Figer la version et le commit GovStack, les contrats OpenAPI et leurs licences ; réaliser une comparaison exigence par exigence.

- Vérifier les versions, configurations, fonctionnalités et preuves de conformité réellement disponibles dans le RSIA.

- Fixer les conventions d'adressage, classes de membres, identifiants, interfaces d'annuaire et correspondances d'erreurs.

- Valider le transport du contexte d'usager et de délégation, les audiences et le mécanisme de vérification de bout en bout.

- Valider l'articulation entre habilitation des tiers, réseau dédié, certificats et domaine interadministrations ; désigner les autorités compétentes.

- Fixer la politique de journalisation, de preuve, d'accès, de conservation et de purge ; confirmer les bases juridiques applicables.

- Arbitrer la place du Pub/Sub et le besoin d'un connecteur MCP dédié ; fixer les objectifs de disponibilité, reprise, charge et révocation.

- Produire les pièces 2 à 7 du dossier, exécuter les essais en sandbox et faire relire la spécification par les équipes compétentes.

## Références documentaires (`§ 10.5`)

Documents nationaux de travail : TOGOSTACK — catalogue des livrables, notamment familles B, C, F et G ; TOGOSTACK — cadre de spécification et exigences transversales (v0.1) ; togostack-bb-identite — Identité et délégation (v0.1). Ces documents sont des projets et leurs arbitrages restent à confirmer.

Sources amont consultées le 12 décembre 2026 :

- GovStack Information Mediator : https://specs.govstack.global/information-mediator

- Historique : https://specs.govstack.global/information-mediator/1-version-history

- Description : https://specs.govstack.global/information-mediator/2-description

- Exigences transversales : https://specs.govstack.global/information-mediator/5-cross-cutting-requirements

- Exigences fonctionnelles : https://specs.govstack.global/information-mediator/6-functional-requirements

- Modèle de données : https://specs.govstack.global/information-mediator/7-data-structures

- Interfaces : https://specs.govstack.global/information-mediator/8-service-apis

- Dépôt et contrats : https://github.com/GovStackWorkingGroup/bb-information-mediator

- Gabarit : https://specs.govstack.global/architecture/development/5-specification-framework/5.4-specification-template

La section amont 9 n'a pas pu être consultée directement ; les parcours de la présente version sont donc des propositions nationales et non une traduction de cette section. Le texte est une rédaction originale contextualisée, avec renvois aux sources amont plutôt qu'une reproduction intégrale des spécifications.

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
