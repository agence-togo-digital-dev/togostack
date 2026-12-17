# 1. Description — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

## Cadre et statut de la proposition

Identifiant : togostack-bb-mediateur
Version : 0.1.0 — Projet soumis à revue
Date : 12 décembre 2026
Référentiels hérités : togostack-cfr 
Classe de service proposée : Critique, à confirmer.

Cette spécification décrit une capacité fonctionnelle et ses interfaces, indépendamment du logiciel qui la réalise. Elle constitue la première pièce du dossier de brique de la famille C. Les contrats exécutables, schémas, suites automatisées, guide et configuration de référence sont des pièces distinctes. Les exigences ci-dessous sont des propositions, non des obligations réglementaires déjà opposables.

## 2.1 Objectif

Le Médiateur d'échange permet aux applications et aux briques de différents organismes de communiquer par des interfaces publiées, sous contrôle des participants et avec des preuves d'échange. Il fournit un mécanisme commun de transport, d'adressage, de découverte, d'autorisation technique, de journalisation et de supervision. Il peut également assurer la distribution asynchrone d'événements.

## 2.2 Périmètre et contexte national

Conformément au projet de cadre TogoStack (ARC-03), tout échange entre administrations passe par cette brique ; un échange interne à une administration peut utiliser directement des interfaces autorisées. Ce choix est plus prescriptif que la recommandation générale de GovStack. Les acteurs externes passent par un point d'accès distinct (ARC-04, ARC-11) ; leur admission relève de la brique Habilitation des tiers. Le point d'accès n'est pas assimilé au médiateur et ne dispense pas des contrôles du fournisseur.

Les données métier restent sous la responsabilité de leur organisme producteur. La brique n'instaure aucun droit nouveau d'accès aux données : l'autorisation technique d'une application ne remplace ni une base juridique, ni une convention de partage, ni une autorisation de l'usager lorsque celle-ci est nécessaire. L'accès à un service ne vaut pas consentement.

## 2.3 Limites

Le médiateur ne définit ni les processus administratifs, ni la sémantique des données métier, ni les règles de décision des applications. Il ne fournit pas un registre métier, une fédération d'identités humaines, un portail public, une passerelle d'API publique ou un moteur ETL. Il n'altère pas les contenus métier ; l'adaptation d'un système historique relève d'un adaptateur explicite en dehors du transport. Il ne garantit pas une transaction distribuée atomique ni une livraison exactement une fois.

## 2.4 Architecture logique et responsabilités

![Architecture logique du Médiateur d'échange](assets/mediator-logical-architecture.png)

Le plan de contrôle gère la confiance, les participants et la configuration ; le plan de données transporte les échanges. Un service central de contrôle n'implique pas une centralisation des contenus métier. Le fournisseur conserve la décision d'autoriser son service et le consommateur reste responsable de l'usage des données. L'exploitant maintient la disponibilité, les configurations et les preuves techniques ; les autorités compétentes fixent les règles d'adhésion et de sécurité.

## 2.5 Dépendances

| Brique ou cadre | Articulation |
|---|---|
| togostack-bb-identite | Identités applicatives et contexte d'usager ou de délégation, selon le contrat applicable |
| togostack-bb-autorisations | Autorisations fines ; le fournisseur vérifie les droits métier |
| togostack-bb-habilitation | Admission, suspension et révocation des tiers |
| togostack-bb-consentement | Vérification du consentement lorsque le régime d'accès l'exige |
| togostack-bb-catalogue | Référencement des données et métadonnées de gouvernance ; distinct de l'annuaire technique |
| togostack-bb-referentiels | Sources de référence accessibles via des services publiés |
| togostack-bb-guichet | Orchestration des démarches consommant les services |
| B3, B7, B9 | Architecture d'interopérabilité, profils et exigences d'exploitation |

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
