# 5. Exigences fonctionnelles — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

### 6.1 Interface d'administration

| Réf. | Niveau | Exigence | Fonction / origine | Vérification |
|---|---|---|---|---|
| FR-01 | DEVRAIT | Distinguer les rôles d'administration de l'écosystème, du membre et de l'application, avec des périmètres de gestion distincts. | KF-01 / G §6.1 | T-01 |
| FR-02 | DEVRAIT | Permettre à l'administrateur habilité de gérer l'inscription et le retrait des membres et applications. | KF-01 / G §6.1 | T-02 |
| FR-03 | DEVRAIT | Offrir une interface de gestion locale des services et droits associés au point d'échange. | KF-01 / G §6.1 | T-01 |
| FR-04 | DOIT | Intégrer la gestion du cycle de vie des comptes d'administration à la brique Identité ; refuser les comptes désactivés selon la politique applicable. | KF-01 / G §6.1, TG | T-01 |

### 6.2 Enregistrement des participants, services et droits

| Réf. | Niveau | Exigence | Fonction / origine | Vérification |
|---|---|---|---|---|
| FR-05 | DOIT | Inscrire un membre après transmission et validation de ses informations par une autorité habilitée. | KF-01 / G §6.2 | T-02 |
| FR-06 | DOIT | Inscrire une application après validation, avec identifiant stable et rattachement à un membre actif. | KF-01 / G §6.2 | T-02 |
| FR-07 | DOIT | Enregistrer un service avec son fournisseur, sa description et son contrat OpenAPI 3 ou supérieur. | KF-01 / G §6.2 | T-03 |
| FR-08 | DOIT | Permettre l'activation et la désactivation des opérations publiées. | KF-01 / G §6.2 | T-03 |
| FR-09 | DOIT | Associer une demande d'accès à une application consommatrice, un fournisseur et un service ou un ensemble d'opérations identifié. | KF-01 / G §6.2 | T-04 |
| FR-10 | DOIT | N'activer l'autorisation technique qu'après décision du fournisseur habilité ; permettre son retrait. | KF-01 / G §6.2 | T-04 |
| FR-11 | DOIT | Associer l'autorisation à une référence de décision ou de convention lorsque le régime national de partage l'exige, sans stocker inutilement son contenu. | KF-01 / TG | T-04 |
| FR-12 | DOIT | Permettre la suspension et la révocation d'un membre, d'une application, d'un droit ou d'un certificat, avec propagation contrôlée. | KF-01 / TG | T-05 |

### 6.3 Accès aux services

| Réf. | Niveau | Exigence | Fonction / origine | Vérification |
|---|---|---|---|---|
| FR-13 | DOIT | Acheminer les appels REST sécurisés au fournisseur identifié par l'adresse logique du service, conformément à la section 8. | KF-01 / G §6.3 | T-06 |
| FR-14 | DOIT | Authentifier les parties techniques selon la chaîne de confiance applicable ; rejeter les identités inconnues ou invalides. | KF-01 / G §6.3 | T-07 |
| FR-15 | DOIT | Vérifier l'autorisation de l'application pour l'opération demandée avant de transmettre l'appel au fournisseur. | KF-01 / G §6.2–6.3 | T-04 |
| FR-16 | DOIT | Préserver l'intégrité des éléments métier transmis et restituer le résultat du fournisseur sans inventer de réponse métier. | KF-01 / G §6.3, TG | T-06 |
| FR-17 | DOIT | Distinguer les erreurs techniques du médiateur des réponses métier du fournisseur et fournir un identifiant de corrélation. | KF-01 / TG | T-08 |
| FR-18 | DOIT | Lorsque l'opération est exécutée pour un usager, transmettre son contexte d'identité ou de délégation selon un contrat de confiance validé ; empêcher la substitution par un simple en-tête non vérifié. | KF-01 / TG, SEC-03 | T-09 |
| FR-19 | DOIT | Limiter les accès des tiers au chemin d'accès autorisé, après vérification de leur habilitation ; ne pas les admettre directement dans le domaine interadministrations sans décision explicite. | KF-01 / TG, ARC-04/11 | T-10 |

### 6.4 Services d'annuaire

| Réf. | Niveau | Exigence | Fonction / origine | Vérification |
|---|---|---|---|---|
| FR-20 | DOIT | Permettre la découverte des membres, applications et services publiés selon les règles de visibilité. | KF-02 / G §6.4 renforcé TG | T-11 |
| FR-21 | DOIT | Permettre de distinguer les services publiés des services effectivement accessibles au consommateur. | KF-02 / G §6.4, TG | T-11 |
| FR-22 | DOIT | Permettre la récupération de la description OpenAPI d'un service visible et de sa version. | KF-02 / G §6.4 renforcé TG | T-11 |
| FR-23 | DEVRAIT | Fournir une interface de consultation destinée aux intégrateurs et administrateurs. | KF-02 / G §6.4 | T-11 |

### 6.5 Publication et abonnement (Pub/Sub)

Le profil de base ne rend pas Pub/Sub obligatoire, conformément à l'évolution GovStack 1.1.0/1.1.1. Les recommandations ci-dessous s'appliquent à une implémentation offrant cette capacité ; les exigences conditionnelles sont obligatoires pour le profil événementiel proposé.

| Réf. | Niveau | Exigence | Fonction / origine | Vérification |
|---|---|---|---|---|
| FR-24 | DEVRAIT | Permettre de déclarer des salles et types d'événements avec leurs schémas. | KF-03 / G §6.5 | T-12 |
| FR-25 | DEVRAIT | Permettre à un producteur autorisé de publier et à un consommateur autorisé de gérer ses abonnements. | KF-03 / G §6.5 | T-12 |
| FR-26 | DEVRAIT | Distribuer les événements aux abonnés actifs, y compris après une indisponibilité temporaire, suivant une politique de reprise configurable. | KF-03 / G §6.5 | T-13 |
| FR-27 | DEVRAIT | Fournir un identifiant d'événement, un accusé de réception et le statut de distribution par abonné. | KF-03 / G §6.5 | T-13 |
| FR-28 | DOIT si profil événementiel | Contrôler les droits de publication et de souscription, isoler les salles et tracer chaque tentative de livraison. | KF-03 / TG | T-12, T-13 |
| FR-29 | DOIT si profil événementiel | Documenter les garanties de livraison, la durée de vie et le traitement des échecs définitifs ; permettre la déduplication par identifiant. | KF-03 / TG | T-13 |

### 6.6 Journalisation et audit

| Réf. | Niveau | Exigence | Fonction / origine | Vérification |
|---|---|---|---|---|
| FR-30 | DOIT | Enregistrer pour chaque requête et réponse les identifiants, parties, horodatages et résultats permettant de corréler l'échange. | KF-04 / G §6.5 | T-14 |
| FR-31 | DOIT | Produire des preuves cryptographiques signées et horodatées de l'échange entre points d'échange, vérifiables selon la politique de confiance. | KF-04 / G §6.5 | T-14 |
| FR-32 | DOIT | Journaliser les modifications de configuration et tentatives administratives réussies ou échouées, avec acteur et date. | KF-04 / G §6.5 | T-15 |
| FR-33 | DOIT | Permettre aux acteurs habilités de rechercher les traces et d'obtenir des statistiques par membre, application, service et statut. | KF-04 / G §6.5 | T-15 |
| FR-34 | DOIT | Restreindre les consultations de preuves et journaliser leur accès ; appliquer la conservation et la purge autorisées. | KF-04 / TG | T-15 |

### 6.7 Supervision, disponibilité et capacité

| Réf. | Niveau | Exigence | Fonction / origine | Vérification |
|---|---|---|---|---|
| FR-35 | DOIT | Exposer les indicateurs d'échange : volumes, succès, échecs, durée, tailles et état des services, sans contenu métier. | KF-05 / G §6.6 | T-16 |
| FR-36 | DOIT | Exposer les indicateurs de santé du point d'échange et des ressources nécessaires à son fonctionnement. | KF-05 / G §6.6 | T-16 |
| FR-37 | DOIT | Limiter chaque participant aux indicateurs auxquels son rôle donne accès ; autoriser une vision consolidée aux exploitants mandatés. | KF-05 / G §6.6 | T-16 |
| FR-38 | DEVRAIT | Supporter les déploiements redondants et l'équilibrage de charge des points d'échange lorsque la criticité l'exige. | KF-06 / G §6.7 | T-17 |
| FR-39 | DOIT | Documenter les prérequis réseau, la configuration de capacité et les modalités de reprise de l'implémentation. | KF-06 / G §6.7 | T-17 |
| FR-40 | DOIT | Appliquer une politique de continuité de confiance : refuser les échanges lorsque la validité des informations de sécurité ne peut plus être établie. | KF-06 / TG | T-05, T-17 |

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
