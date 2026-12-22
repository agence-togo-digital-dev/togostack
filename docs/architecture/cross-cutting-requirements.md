# Exigences transversales

`togostack-cfr` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Les exigences transversales s'appliquent à toute brique de la TOGOSTACK, quelle que soit sa fonction. Une brique en hérite automatiquement : sa spécification ne les répète pas, elle ne mentionne que ce qui les étend ou les remplace.

Elles sont 66, réparties en cinq thèmes.

| Thème | Exigences | Ce qu'il couvre |
|---|---|---|
| Architecture et interfaces (ARC) | 13 | Des interfaces publiées, indépendantes du produit, pour que la brique reste remplaçable |
| Sécurité et identité (SEC) | 15 | Une identité gérée par une brique commune, et des droits vérifiés à chaque appel |
| Données et connaissance (DAT) | 16 | Chaque donnée a un propriétaire, un classement et un seul lieu de référence |
| Qualité, résilience et exploitation (QUA) | 14 | Une panne du niveau central ralentit une administration sans l'arrêter ; aucune démarche ne dépend d'un agent IA seul |
| Déploiement et profils (DEP) | 8 | Une brique offre les mêmes interfaces dans les quatre profils de déploiement |

Elles transposent en obligations vérifiables les principes directeurs (B2) et les obligations de deux lois : la loi n° 2018-026 du 7 décembre 2018 sur la cybersécurité et la lutte contre la cybercriminalité, et la loi n° 2019-014 du 29 octobre 2019 relative à la protection des données à caractère personnel. Les exigences propres aux agents IA forment le contrat natif IA (B6).

## Objet et état

Ce document fixe les exigences communes à toutes les briques de la TOGOSTACK.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-cfr` |
| Livrable | B5 du catalogue, Exigences transversales |
| Version | 1.0.0 ; reprend la partie 2 du cadre de spécification et exigences transversales du 26 novembre 2026 |
| État | Publiée |
| S'appuie sur | Cadre de spécification (B4, `togostack-cadre`) pour la forme des exigences ; principes directeurs (B2, `togostack-principes`) ; registre des décisions d'architecture (A7, `togostack-decisions`) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Chaque ligne donne la référence, le niveau, l'énoncé, le mode de vérification (Test, Revue, Audit), la vague d'application aux systèmes existants (V0, V1, V2) et l'origine : P pour un principe directeur, R pour une règle commune du cadre de référence du 20 novembre 2026, § pour une section de ce cadre, DA pour une décision du registre, « Nouveau » pour une exigence propre à la TOGOSTACK. Le niveau s'écrit en capitales (DOIT, NE DOIT PAS, DEVRAIT, PEUT), dans la colonne Niveau et dans l'énoncé ; son sens est défini dans le cadre de spécification (B4).

Il est proposé que les exigences de niveau DOIT et NE DOIT PAS du thème Sécurité soient intangibles : aucune brique ni extension sectorielle ne les assouplit (DA-13). Les autres sont extensibles. Une exigence n'est remplaçable que si elle le dit.

Plusieurs exigences renvoient à une valeur : un délai, une durée, un paramètre. Ces valeurs seront fixées par l'acte de publication, sur proposition des autorités compétentes ; la section 6 les rassemble.

## Architecture et interfaces (ARC)

Une brique est définie par ses interfaces publiées : le produit qui la réalise peut changer sans que les briques voisines soient modifiées. Par exemple, quand la Caisse nationale de sécurité sociale (CNSS) vérifie auprès de l'Office togolais des recettes (OTR) qu'un employeur est à jour de ses déclarations, l'échange passe par le médiateur d'échange (ARC-03) ; un échange entre deux services de la CNSS n'y est pas tenu. Les conventions d'interface sont détaillées dans l'architecture d'interopérabilité (B3).

| Réf. | Niveau | Exigence | Vérification | Vague | Origine |
|---|---|---|---|---|---|
| ARC-01 | DOIT | La brique DOIT exposer toutes ses fonctions par une API (interface de programmation) décrite au format OpenAPI, version 3 ou supérieure, ou par renvoi à une norme publique qui la définit. | Test | V1 | Nouveau |
| ARC-02 | NE DOIT PAS | La brique NE DOIT PAS accéder directement à la base de données d'une autre brique. | Revue | V1 | Nouveau |
| ARC-03 | DOIT | Un échange entre deux administrations DOIT passer par la brique Médiateur d'échange (`togostack-bb-mediateur`) ; un échange interne à une administration n'y est pas tenu. | Audit | V1 | § 5 |
| ARC-04 | DOIT | Un acteur extérieur à l'administration DOIT passer par le point d'accès des tiers. | Audit | V1 | DA-02 |
| ARC-05 | DOIT | La brique DOIT continuer de servir la version majeure précédente de son API au moins douze mois après la publication de la suivante. | Test | V1 | DA-05 |
| ARC-06 | NE DOIT PAS | Une exigence de la brique NE DOIT PAS dépendre d'un produit ou d'un éditeur. | Revue | V1 | P 8 |
| ARC-07 | DEVRAIT | L'implémentation DEVRAIT être un logiciel libre. | Revue | V1 | P 8 |
| ARC-08 | DOIT | La brique DOIT utiliser dans ses échanges les formats communs : encodage UTF-8, dates ISO 8601 en temps universel, identifiants uniques stables. | Test | V1 | Nouveau |
| ARC-09 | DEVRAIT | La brique DEVRAIT séparer du code les textes de ses interfaces pour l'usager, rédigés en français, pour qu'ils puissent être traduits dans les langues nationales. | Revue | V1 | Nouveau |
| ARC-10 | DEVRAIT | Une erreur DEVRAIT renvoyer un code, un message et la cause, dans une forme commune à toutes les briques. | Test | V1 | Nouveau |
| ARC-11 | DOIT | Le point d'accès des tiers DOIT reposer sur un réseau dédié et sur une authentification TLS (Transport Layer Security) du serveur et du client. | Audit | V1 | DA-02 |
| ARC-12 | DEVRAIT | La brique DEVRAIT suivre dans ses API les conventions communes : pagination, filtrage, idempotence des opérations d'écriture. | Test | V2 | Nouveau |
| ARC-13 | DEVRAIT | Une brique DEVRAIT signaler ses changements d'état par des événements au format commun, publiés par le médiateur d'échange. | Test | V2 | Nouveau |

## Sécurité et identité (SEC)

Aucune brique ne gère sa propre identité, et chacune applique elle-même les droits à chaque appel. Il est proposé que les exigences de niveau DOIT et NE DOIT PAS de ce thème soient intangibles (DA-13). Elles mettent en œuvre la loi n° 2018-026 sur la cybersécurité et la lutte contre la cybercriminalité, et les paramètres fixés par l'Agence nationale de la cybersécurité (ANCy).

| Réf. | Niveau | Exigence | Vérification | Vague | Origine |
|---|---|---|---|---|---|
| SEC-01 | DOIT | La brique DOIT déléguer l'authentification à la brique Identité et délégation (`togostack-bb-identite`). | Test | V0 | R 6 |
| SEC-02 | DOIT | La brique DOIT appliquer OAuth 2.0 et OpenID Connect selon les bonnes pratiques de sécurité de la RFC (Request for Comments) 9700 : PKCE (Proof Key for Code Exchange) obligatoire, flux implicite et flux par mot de passe exclus. | Test | V0 | P 3 |
| SEC-03 | DOIT | La brique DOIT vérifier les droits à chaque appel, sur l'identité de l'usager final et non sur un compte technique partagé. | Test | V0 | P 4 |
| SEC-04 | DOIT | Une organisation tierce DOIT être habilitée, avec un certificat délivré par l'autorité désignée, avant d'accéder à la brique. | Audit | V0 | DA-02 |
| SEC-05 | DOIT | Tout échange DOIT être chiffré en transit, avec les paramètres fixés par l'ANCy. | Test | V0 | Nouveau |
| SEC-06 | DOIT | La brique DOIT chiffrer au repos les données classées sensibles. | Audit | V1 | Nouveau |
| SEC-07 | NE DOIT PAS | Un secret NE DOIT PAS figurer dans le code ni dans une configuration versionnée. | Test | V0 | Nouveau |
| SEC-08 | DOIT | La brique DOIT journaliser chaque accès et chaque action au format commun. | Test | V0 | R 8 |
| SEC-09 | DOIT | Un compte technique DOIT être limité aux droits nécessaires à sa fonction. | Audit | V0 | Nouveau |
| SEC-10 | DOIT | Un correctif de sécurité DOIT être appliqué dans le délai fixé pour la classe de service de la brique. | Audit | V0 | § 8 |
| SEC-11 | DEVRAIT | Un test d'intrusion DEVRAIT précéder l'homologation de tout système exposé. | Revue | V0 | Nouveau |
| SEC-12 | DEVRAIT | La liste des composants logiciels et de leurs versions DEVRAIT être publiée avec chaque version. | Revue | V0 | Nouveau |
| SEC-13 | DOIT | Le journal DOIT être protégé contre toute modification, par scellement ou par stockage en écriture seule. | Audit | V1 | R 8 |
| SEC-14 | DOIT | Le journal DOIT être conservé pendant la durée fixée pour chaque type d'événement. | Revue | V0 | R 8 |
| SEC-15 | DOIT | Un incident de sécurité DOIT être signalé aux autorités compétentes, ANCy et Instance de protection des données à caractère personnel (IPDCP) selon le cas, dans le délai fixé. | Revue | V0 | Nouveau |

## Données et connaissance (DAT)

Chaque donnée a un propriétaire, un classement et un seul lieu de référence ; un agent IA ne s'appuie que sur une donnée dont l'origine est connue. Les exigences relatives aux données personnelles mettent en œuvre la loi n° 2019-014 et sont contrôlées avec l'Instance de protection des données à caractère personnel (IPDCP). La fiche de métadonnées, la taxonomie nationale et la grille de classification sont définies dans le modèle commun de données et de connaissance (B10).

| Réf. | Niveau | Exigence | Vérification | Vague | Origine |
|---|---|---|---|---|---|
| DAT-01 | DOIT | Toute donnée ou tout document DOIT avoir un propriétaire désigné : l'administration qui le produit. | Revue | V1 | P 2 |
| DAT-02 | DOIT | Toute connaissance publiée DOIT porter la fiche de métadonnées commune et un thème de la taxonomie nationale. | Test | V2 | R 1 |
| DAT-03 | DOIT | Une connaissance DOIT être validée par le responsable données de son producteur avant sa publication. | Test | V2 | R 2 |
| DAT-04 | DOIT | Toute donnée DOIT être classée selon la grille nationale de classification. | Revue | V1 | § 11 |
| DAT-05 | DOIT | Tout produit de données DOIT être déclaré au catalogue national. | Test | V2 | § 5 |
| DAT-06 | DOIT | Chaque type de document ou de donnée DOIT avoir un seul système maître, auquel les autres systèmes renvoient. | Revue | V1 | § 5 |
| DAT-07 | DOIT | Une donnée de référence DOIT être lue dans son registre de référence ; une copie locale est admise si elle est datée et rafraîchie. | Revue | V1 | Nouveau |
| DAT-08 | DOIT | Un traitement de données personnelles DOIT respecter la loi n° 2019-014 : finalité déclarée, données limitées au nécessaire, consentement vérifié quand il est requis. | Audit | V1 | Nouveau |
| DAT-09 | DOIT | La brique DOIT permettre l'export complet de ses données et de ses documents dans des formats ouverts. | Test | V1 | § 8 |
| DAT-10 | DOIT | Chaque type de document DOIT avoir une durée de conservation fixée, à l'échéance de laquelle il est versé à l'archivage ou détruit. | Revue | V1 | Nouveau |
| DAT-11 | DOIT | La brique DOIT faire remonter au niveau national l'index et les métadonnées de ses contenus. | Test | V2 | R 3 |
| DAT-12 | DOIT | Une donnée personnelle ou classée sensible DOIT être hébergée au Togo, sauf dérogation écrite. | Audit | V1 | Nouveau |
| DAT-13 | DOIT | Un traitement de données personnelles à risque élevé DOIT faire l'objet d'une analyse d'impact avant sa mise en service. | Revue | V1 | Nouveau |
| DAT-14 | NE DOIT PAS | Un contenu NE DOIT PAS remonter au niveau national s'il n'est pas validé et de portée générale. | Test | V2 | R 3 |
| DAT-15 | DOIT | Tout niveau inférieur, sectoriel ou local, DOIT appliquer la norme nationale. | Revue | V1 | R 4 |
| DAT-16 | DEVRAIT | Un échange DEVRAIT utiliser les identifiants nationaux quand ils existent : identifiant de l'e-ID, l'identité numérique nationale, pour une personne, numéro d'immatriculation pour une entreprise. | Revue | V1 | Nouveau |

## Qualité, résilience et exploitation (QUA)

Une panne du niveau central ralentit une administration sans l'arrêter, et aucune démarche ne dépend d'un agent IA seul. Les classes de service et les objectifs de reprise sont détaillés dans le livrable Résilience, exploitation et support (B9).

| Réf. | Niveau | Exigence | Vérification | Vague | Origine |
|---|---|---|---|---|---|
| QUA-01 | DOIT | La brique DOIT déclarer sa classe de service : Critique, Importante ou Standard. | Revue | V1 | § 8 |
| QUA-02 | DOIT | Une brique de classe Critique DOIT être redondée, avec une bascule testée. | Audit | V1 | § 8 |
| QUA-03 | DOIT | La brique DOIT disposer d'une sauvegarde hors site de ses bases et de ses configurations, dont la restauration est testée à intervalle fixe. | Audit | V1 | § 8 |
| QUA-04 | DOIT | Toute démarche DOIT rester réalisable sans agent IA. | Test | V1 | § 8 |
| QUA-05 | DOIT | Une brique locale d'une administration DOIT continuer de fonctionner quand le niveau central est injoignable ; seuls les échanges avec ce niveau sont suspendus. | Test | V2 | P 7 |
| QUA-06 | DOIT | La brique DOIT publier son état de santé, ses mesures et ses traces au format commun. | Test | V1 | R 8 |
| QUA-07 | DOIT | La documentation d'installation, d'exploitation et d'interface DOIT être fournie en français. | Revue | V1 | Nouveau |
| QUA-08 | DOIT | La brique DOIT être livrée avec ses tests automatisés, rejouables sans outil propriétaire. | Test | V2 | § 10 |
| QUA-09 | DEVRAIT | Une interface pour l'usager DEVRAIT respecter le niveau AA des règles d'accessibilité WCAG 2.1 (Web Content Accessibility Guidelines). | Revue | V1 | Nouveau |
| QUA-10 | DOIT | L'exploitant de la brique DOIT appliquer les versions de la distribution dans le délai fixé ; la distribution propose une version à support long. | Audit | V1 | § 8 |
| QUA-11 | DEVRAIT | La brique DEVRAIT déclarer ses objectifs chiffrés de temps de réponse et de charge. | Revue | V1 | Nouveau |
| QUA-12 | DEVRAIT | Une interface pour l'usager DEVRAIT rester utilisable à faible débit, dans la limite de poids de page fixée. | Test | V1 | Nouveau |
| QUA-13 | DEVRAIT | Toute démarche en ligne DEVRAIT avoir un canal assisté : un agent public la réalise au guichet pour l'usager, avec son accord tracé. | Revue | V1 | Nouveau |
| QUA-14 | PEUT | La brique PEUT offrir par SMS (minimessage) le suivi d'une démarche et ses notifications, et par USSD (codes courts composés sur le téléphone) les démarches simples. | Revue | V1 | Nouveau |

## Déploiement et profils (DEP)

Une brique offre les mêmes interfaces dans les quatre profils ; seuls changent le lieu d'exécution et l'exploitant. Les profils sont définis dans le livrable Profils de déploiement (B7) et l'architecture embarquée dans le livrable Architecture embarquée (B12). DEP-06 est remplaçable par l'homologation propre au profil Confidentiel.

| Réf. | Niveau | Exigence | Vérification | Vague | Origine |
|---|---|---|---|---|---|
| DEP-01 | DOIT | La spécification DOIT décrire le comportement de la brique dans chaque profil : Hébergé, Standard, Confidentiel, Périphérie. | Revue | V2 | P 1 |
| DEP-02 | DOIT | La brique DOIT offrir des interfaces identiques dans tous les profils. | Test | V2 | P 1 |
| DEP-03 | DOIT | En profil Hébergé, la brique DOIT cloisonner les données de chaque administration dans les instances partagées. | Test | V2 | § 6 |
| DEP-04 | NE DOIT PAS | Un changement de profil NE DOIT PAS obliger à refaire les agents IA ni la base de connaissance. | Test | V2 | § 6 |
| DEP-05 | DOIT | La spécification DOIT déclarer la variante embarquée de la brique, ou indiquer qu'elle n'en a pas. | Test | V2 | § 8 |
| DEP-06 | NE DOIT PAS | En profil Confidentiel, une donnée classifiée NE DOIT PAS sortir de l'installation, y compris dans les traces, qui restent sur place au format commun. | Audit | V2 | § 6 |
| DEP-07 | DOIT | La brique DOIT s'installer par la distribution automatisée, sans opération manuelle non documentée. | Test | V2 | § 9 |
| DEP-08 | DOIT | En profil Périphérie, le service DOIT être rendu hors connexion et se resynchroniser sans perte. | Test | V2 | § 8 |

## Valeurs à fixer par l'acte de publication

Les exigences suivantes renvoient à une valeur que l'acte de publication fixera ; tant qu'elle n'est pas fixée, l'exigence s'applique avec la valeur que l'administration déclare dans son dossier de conformité, sous le contrôle du régulateur.

| Exigence | Valeur | Proposée par |
|---|---|---|
| SEC-04 | Autorité qui délivre et révoque les certificats des tiers (DA-23) | Régulateur, ANCy |
| SEC-05 | Paramètres de chiffrement en transit (DA-24) | ANCy |
| SEC-14 | Durée de conservation des journaux, par type d'événement (DA-25) | Régulateur, IPDCP |
| SEC-10, QUA-10 | Délais d'application des correctifs et des versions, par classe de service (DA-26) | Exploitants, ANCy |
| SEC-15 | Délai de signalement d'un incident de sécurité | ANCy, IPDCP |
| QUA-03 | Intervalle des tests de restauration (DA-27) | Exploitants |
| QUA-06 | Format commun des traces ; OpenTelemetry est envisagé comme format candidat, la décision reste ouverte (DA-28) | Comité d'architecture |
| QUA-12 | Poids maximal d'une page pour l'usager | Comité d'architecture |
| DAT-04 | Grille nationale de classification des données (DA-29) | Régulateur |

## Correspondance avec les textes

Les exigences transversales mettent en œuvre deux lois ; le tableau indique, pour chacune, les exigences qui la traduisent.

| Texte | Exigences qui le traduisent |
|---|---|
| Loi n° 2018-026 du 7 décembre 2018 sur la cybersécurité et la lutte contre la cybercriminalité | SEC-01 à SEC-15 ; QUA-02, QUA-03 ; DEP-06 |
| Loi n° 2019-014 du 29 octobre 2019 relative à la protection des données à caractère personnel | DAT-08, DAT-10, DAT-12, DAT-13 ; SEC-06, SEC-08, SEC-14, SEC-15 |
| Normes techniques | OpenAPI 3 (ARC-01) ; ISO 8601 (ARC-08) ; OAuth 2.0, OpenID Connect et RFC 9700 (SEC-02) ; WCAG 2.1 niveau AA (QUA-09) |
