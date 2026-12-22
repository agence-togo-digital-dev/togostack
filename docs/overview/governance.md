# Charte de gouvernance

`togostack-gouvernance` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

La TOGOSTACK est le référentiel national d'architecture numérique de l'État togolais : des règles publiques, des briques réutilisables et des tests, qui disent comment toute administration construit et achète ses services numériques. Inspirée de GovStack, elle sera rendue opposable par décret, et l'Agence Togo Digital (ATD) en est le régulateur.

La charte de gouvernance dit qui propose, qui rédige, qui valide et qui publie chaque élément de la TOGOSTACK : spécifications, exigences, distribution, avis conformes, dérogations et certifications. Un référentiel ne devient opposable que si chaque décision a une autorité et un responsable ; la charte les désigne.

Elle sépare les rôles : ceux qui écrivent une règle ne l'appliquent pas à un projet, et ceux qui conduisent un projet ne jugent pas sa conformité.

| Étape | Qui | Comment |
|---|---|---|
| Proposer | Toute administration, tout opérateur, tout éditeur, toute personne | Par une demande déposée dans le dépôt de référence |
| Rédiger | Un groupe de travail par brique ou par thème, animé par un rapporteur | En versions de projet, soumises aux revues prévues par le processus de spécification (A3) |
| Valider | Le comité d'architecture | Il déclare un texte « Candidate » une fois testé sur la GovTech Sandbox ou sur un pilote |
| Publier | L'ATD, régulateur | Le directeur général signe l'acte qui rend une version opposable |
| Appliquer | L'ATD, régulateur, par une cellule de conformité distincte des équipes de projet | Avis conformes, dérogations, certifications |
| Arbitrer | Le directeur général de l'ATD, puis le ministre chargé du numérique | En dernier recours, par décision écrite et motivée |

## Objet et état

Ce document fixe les rôles, les instances et les règles de décision de la TOGOSTACK. Il s'applique à tous les livrables du catalogue et à toutes les décisions prises sur leur fondement.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-gouvernance` |
| Livrable | A2 du catalogue, Charte de gouvernance |
| Version | 1.0.0 |
| État | Publiée |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Les obligations que pose la charte sont numérotées GOV et écrites comme les exigences du cadre de spécification (B4) : un niveau (DOIT, NE DOIT PAS, DEVRAIT, PEUT), un énoncé en une phrase qui reprend ce mot-clé en capitales, un mode de vérification (Revue ou Audit) et une origine (GovStack, cadre de spécification, catalogue des livrables, ou « Nouveau » pour une règle propre à la TOGOSTACK). Chaque section se termine par ses règles.

## Principes de gouvernance

### Constats et besoins

La TOGOSTACK a besoin d'une gouvernance écrite, parce que plusieurs institutions y contribuent et que ses règles deviendront obligatoires.

| Constat | Besoin |
|---|---|
| Le cadre de spécification confie des décisions à un comité d'architecture, à des groupes de travail et au régulateur ; ces instances n'existent pas encore | Créer ces instances, fixer leur composition, leur mandat et leur règle de décision |
| Plusieurs institutions interviennent : ATD, Togo AI Lab, Société d'infrastructures numériques (SIN), Agence nationale de la cybersécurité (ANCy), Agence nationale d'identification (ANID), Instance de protection des données à caractère personnel (IPDCP), ministères | Dire ce que chacune décide, rédige, exploite ou contrôle, pour éviter les doublons comme les vides |
| Une fois le décret adopté, une spécification publiée s'impose aux projets et aux marchés publics | Pouvoir dire, pour chaque version opposable, qui l'a validée, quand et sur quel fondement |
| Administrations, éditeurs et intégrateurs veulent contribuer à la rédaction | Ouvrir la rédaction sans perdre la cohérence, et sans laisser un intérêt commercial orienter une règle |
| GovStack est un référentiel volontaire ; la TOGOSTACK est portée par un régulateur | Reprendre ses groupes de travail ouverts, et y ajouter une autorité qui publie et qui tranche |

### Six principes

Six principes guident toutes les règles de la charte.

| Principe | Ce qu'il implique |
|---|---|
| Une décision, une autorité | Chaque décision a une seule instance qui en répond ; les autres sont consultées ou informées. |
| La règle, la réalisation et le contrôle séparés | Ceux qui écrivent une spécification, ceux qui construisent son implémentation de référence et ceux qui vérifient la conformité ne sont pas les mêmes équipes. |
| Une revue indépendante du porteur | Aucun porteur de projet, ATD comprise, ne juge la conformité de son propre projet. |
| Des décisions écrites et motivées | Toute décision est inscrite au registre des décisions (A7), avec ses motifs et les options écartées. |
| Une participation ouverte, des intérêts déclarés | Chacun peut proposer et commenter ; ceux qui rédigent ou décident déclarent leurs intérêts et se retirent quand ils sont en cause. |
| Décider au plus près | Une question se règle dans le groupe de travail quand c'est possible ; ne remonte au comité, puis au directeur général, que ce qui n'a pas trouvé d'accord. |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| GOV-01 | DOIT | Chaque décision prévue par la charte DOIT avoir une seule instance qui en répond. | Revue | Nouveau |
| GOV-02 | DOIT | Toute décision d'une instance DOIT être inscrite au registre des décisions (A7), avec sa date, ses motifs et les options écartées. | Revue | Catalogue |

## Acteurs et instances

### Les institutions

L'ATD est le régulateur de la TOGOSTACK ; les autres institutions l'exploitent, la contrôlent dans leur domaine ou l'appliquent.

| Institution | Rôle dans la TOGOSTACK | Ce qu'elle décide |
|---|---|---|
| ATD, régulateur | Publie le référentiel, rend les avis conformes, accorde les dérogations, certifie, tient les registres. Pilote l'architecture de référence et la production des spécifications. Gouverne les versions de la distribution et le référentiel de certification | La publication, la dépréciation et le retrait d'une version ; les avis conformes ; les dérogations ; les certifications |
| Togo AI Lab | Opérateur : construit et exploite des briques et leur implémentation de référence, notamment pour l'IA ; contribue à la distribution et à la GovTech Sandbox. La répartition précise relève de la convention entre opérateurs (H5) | L'organisation technique de ce qu'il opère, dans le respect des spécifications |
| SIN | Opérateur d'infrastructures : hébergement et réseau sur lesquels reposent les instances partagées, selon la convention entre opérateurs (H5) | L'organisation technique de ce qu'elle opère, dans le respect des spécifications |
| ANCy | Fixe les règles de sécurité ; homologue les systèmes exposés ou sensibles ; conduit les audits de sécurité | Les paramètres de sécurité qui relèvent d'elle ; l'homologation de sécurité |
| ANID | Opère l'identité fondamentale (e-ID) ; consultée sur toute spécification qui y touche | Les conditions d'accès à l'e-ID |
| IPDCP | Contrôle la protection des données personnelles ; consultée sur les exigences qui y touchent ; conduit les contrôles correspondants | Ses avis et ses décisions au titre de la loi n° 2019-014 du 29 octobre 2019 relative à la protection des données à caractère personnel |
| Ministères et administrations | Appliquent le référentiel ; proposent des évolutions ; envoient des représentants aux groupes de travail. Le ministère chef de file d'un secteur rédige l'extension sectorielle | Leurs choix de projet, dans le respect du référentiel ; leurs demandes de dérogation |
| Éditeurs, intégrateurs, startups | Contribuent aux groupes de travail ; font tester et certifier leurs logiciels et leurs professionnels | Rien au nom de l'État |
| Ministre chargé du numérique | Porte le projet de décret ; dernier niveau d'arbitrage et de recours | Les recours contre les décisions qui portent sur un projet de l'ATD |

L'IPDCP est consultée mais ne vote dans aucune instance de la TOGOSTACK : elle garde ainsi son entière indépendance pour contrôler, plus tard, les systèmes construits selon le référentiel.

### Au sein de l'ATD, trois fonctions séparées

L'ATD exerce trois fonctions dans la TOGOSTACK ; la charte les confie à des équipes distinctes, pour qu'aucune ne contrôle son propre travail.

| Fonction | Ce qu'elle fait | Qui l'exerce |
|---|---|---|
| Conformité | Instruit les avis conformes, les dérogations et les certifications ; tient les registres ; conduit ou commande les audits | Une cellule de conformité de la Gouvernance digitale, qui ne conduit aucun projet |
| Architecture | Pilote l'architecture de référence ; tient le secrétariat de la TOGOSTACK ; fournit des rapporteurs aux groupes de travail | La Gouvernance digitale, hors cellule de conformité |
| Produit | Conduit des projets, des produits numériques et des plateformes | Les équipes de projet et de produit de l'ATD |

### Le comité d'architecture

Le comité d'architecture veille à la cohérence de l'ensemble : il valide les spécifications, crée les groupes de travail et arrête les avis sur les projets de l'ATD.

| Rubrique | Règle |
|---|---|
| Mandat | Accepter ou refuser les propositions de spécification ; créer, mettre en sommeil et dissoudre les groupes de travail ; déclarer une spécification « Candidate » et recommander sa publication ; fixer les valeurs techniques communes que le cadre lui confie, comme le format des traces ou les plafonds des agents IA ; désigner l'implémentation de référence d'une brique ; arrêter les avis et les dérogations sur les projets de l'ATD ; régler les désaccords entre groupes de travail |
| Présidence | Le responsable de la Gouvernance digitale de l'ATD |
| Membres avec voix délibérative | Le président et un autre représentant de la Gouvernance digitale ; un représentant du Togo AI Lab ; un de la SIN ; un de l'ANCy ; un de l'ANID ; trois directeurs des systèmes d'information de ministères, désignés pour un an par rotation. Les membres extérieurs à l'ATD et aux opérateurs sont ainsi majoritaires |
| Membres consultatifs | L'IPDCP ; les rapporteurs des groupes de travail, pour les points qui les concernent ; toute personne invitée par le président |
| Ce qui est exclu | Un éditeur, un intégrateur ou un prestataire ne siège pas au comité ; il s'exprime dans les groupes de travail et lors des revues |
| Séances | Une séance ordinaire par mois ; une séance extraordinaire à la demande du président ou d'un tiers des membres |
| Quorum | La moitié des membres délibératifs, dont au moins deux membres extérieurs à l'ATD |
| Règle de décision | Le consensus ; à défaut, la majorité des membres présents ; en cas d'égalité, la voix du président est prépondérante. Lorsque le comité arrête un avis sur un projet de l'ATD, les membres de l'ATD ne votent pas et le doyen des membres extérieurs préside |
| Secrétariat | Le secrétariat de la TOGOSTACK : ordre du jour diffusé une semaine avant la séance, compte rendu publié, décisions inscrites au registre A7 |

### Les groupes de travail

Chaque brique, et chaque thème transversal qui le justifie, a un groupe de travail qui rédige sa spécification et la fait vivre après publication.

| Rubrique | Règle |
|---|---|
| Création | Par le comité d'architecture, qui fixe le mandat, le livrable attendu et l'échéance |
| Rapporteur | Désigné par le comité, de préférence dans l'équipe qui exploitera l'implémentation de référence. Il tient la plume, conduit les échanges et présente le texte au comité |
| Membres | L'opérateur de la brique ; des administrations qui l'utilisent ; l'ANCy, l'ANID ou l'IPDCP quand la brique touche à leur domaine ; des éditeurs, intégrateurs et experts, après déclaration d'intérêts |
| Ouverture | Toute personne peut suivre les travaux et commenter. La qualité de membre est accordée par le rapporteur, sur demande |
| Décision | Par consensus ; un désaccord persistant est porté au comité, avec les positions écrites des parties |
| Méthode | Travail dans le dépôt de référence (G1) ; une demande de modification par changement ; commentaires et réponses tracés. Le détail relève du processus de spécification (A3) et du guide de contribution (A4) |
| Durée | Le groupe vit aussi longtemps que la brique ; le comité le met en sommeil quand aucune évolution n'est en cours |

Ce modèle reprend celui de GovStack, où des groupes de travail ouverts, animés par un responsable, rédigent chaque spécification de brique. Il y ajoute un rapporteur désigné par le comité et la déclaration d'intérêts, parce qu'une spécification de la TOGOSTACK deviendra une clause de marché.

### Le secrétariat de la TOGOSTACK

Le secrétariat, tenu par la Gouvernance digitale, fait fonctionner les instances et garde la mémoire des décisions.

- Il tient le dépôt de référence (G1), source unique des textes, et en gère les droits d'écriture.

- Il prépare les ordres du jour du comité et publie ses comptes rendus.

- Il tient le registre des décisions (A7) et le registre des déclarations d'intérêts.

- Il publie les notes de version et la feuille de route (A6).

- Il tient à jour la liste des groupes de travail, de leurs rapporteurs et de leurs membres.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| GOV-03 | NE DOIT PAS | La cellule de conformité de l'ATD NE DOIT PAS conduire ni réaliser de projet. | Audit | Nouveau |
| GOV-04 | DOIT | La majorité des membres délibératifs du comité d'architecture DOIT être extérieure à l'ATD et aux opérateurs. | Revue | Nouveau |
| GOV-05 | NE DOIT PAS | Un éditeur, un intégrateur ou un prestataire NE DOIT PAS siéger au comité d'architecture. | Revue | Nouveau |
| GOV-06 | DOIT | Tout membre d'un groupe de travail ou du comité DOIT déclarer ses intérêts avant de siéger et mettre sa déclaration à jour chaque année. | Audit | Nouveau |
| GOV-07 | DOIT | Un membre DOIT se retirer de toute délibération qui porte sur un produit, un projet ou un marché dans lequel il a un intérêt. | Audit | Nouveau |
| GOV-08 | DOIT | Chaque groupe de travail DOIT avoir un rapporteur désigné par le comité d'architecture. | Revue | GovStack |

## Qui décide quoi

### Le cycle d'une spécification

Chaque état d'une spécification a une instance qui en décide ; seul le régulateur peut rendre une version opposable.

| État | Qui le demande | Qui décide | Condition principale |
|---|---|---|---|
| Proposition | Tout contributeur | Dépôt libre | Une demande décrite dans le dépôt de référence |
| Projet | Le comité, en acceptant la proposition | Le groupe de travail de la brique, qui rédige les versions 0.x | Un mandat et un rapporteur |
| Candidate | Le groupe de travail | Le comité d'architecture | Un texte stable, des commentaires traités, un test sur la GovTech Sandbox ou sur un pilote |
| Publiée | Le comité d'architecture | Le régulateur, par l'acte de publication (H2) | L'avis de l'ANCy, de l'ANID ou de l'IPDCP quand la spécification touche à leur domaine |
| Dépréciée | Le comité d'architecture | Le régulateur | Une version plus récente publiée ; une date de fin annoncée |
| Retirée | Le comité ou la cellule de conformité | Le régulateur | La date de fin atteinte, ou un défaut grave constaté |

Ces états sont ceux du cadre de spécification (§ 1.3) ; la charte nomme les instances qui en décident. Les délais, les pièces à fournir et le traitement des commentaires relèvent du processus de spécification (A3).

Par exemple, la spécification de la brique Identité et délégation, rédigée par son groupe de travail, est déclarée « Candidate » par le comité après un essai sur la GovTech Sandbox avec un service de l'état civil de la commune de Golfe 1 ; elle n'est publiée qu'après l'avis de l'ANID, puisqu'elle touche à l'e-ID.

### Matrice de décision

La matrice donne, pour chaque décision, l'instance qui en répond (A), celle qui la prépare (R), celles qui sont consultées (C) et celles qui sont informées (I) ; chaque ligne n'a qu'un seul A.

| Décision | Régu-lateur (DG de l'ATD) | Cellule de confor-mité | Comité d'archi-tecture | Groupe de travail | Opéra-teurs | ANCy, ANID, IPDCP | Adminis-trations |
|---|---|---|---|---|---|---|---|
| Accepter une proposition et créer un groupe de travail | I |  | A |  | C | C | C |
| Rédiger une version de projet |  |  | I | A | C | C | C |
| Déclarer une spécification « Candidate » | I |  | A | R | C | C | I |
| Publier une version (acte H2) | A | C | R | C | I | C | I |
| Fixer une valeur technique commune (format des traces, plafonds des agents IA) | I |  | A | R | C | C | I |
| Fixer une durée opposable (compatibilité des versions, conservation des journaux) | A | C | R |  | C | C | C |
| Fixer un paramètre de sécurité (chiffrement, délais de correctifs) | I |  | C |  | C | A (ANCy) | I |
| Désigner l'implémentation de référence d'une brique | I |  | A | R | C | C | I |
| Rendre un avis conforme ou accorder une dérogation à une administration | A | R | I |  |  | C | C |
| Rendre un avis conforme ou accorder une dérogation à un projet de l'ATD | R | R | A |  |  | C | I |
| Certifier un logiciel et l'inscrire au catalogue (F9) | A | R | I |  |  | C | I |
| Homologuer la sécurité d'un système exposé ou sensible | I | C |  |  |  | A (ANCy) | C |
| Déprécier ou retirer une version | A | C | R | C | C | C | I |
| Publier un correctif de sécurité urgent | A |  | I | R | C | C | I |
| Régler un désaccord entre opérateurs | A |  | R |  | C |  |  |
| Modifier la charte | A | C | R |  | C | C | C |

### Porteurs des familles de livrables

Chaque famille du catalogue a une entité qui rédige et une instance qui valide ; la publication de ce qui devient opposable reste au régulateur.

| Famille | Rédige | Valide |
|---|---|---|
| A. Fondations et gouvernance | Gouvernance digitale de l'ATD | Comité d'architecture ; la charte est adoptée par le directeur général |
| B. Architecture et exigences transversales | Gouvernance digitale, avec des groupes de travail thématiques ; l'ANCy pour la sécurité, l'IPDCP consultée pour les données personnelles | Comité d'architecture |
| C. Spécifications de briques | Le groupe de travail de chaque brique | Comité d'architecture |
| D. Cas d'usage de référence | Les administrations pilotes, avec la Gouvernance digitale | Comité d'architecture |
| E. Guide de mise en œuvre | Les opérateurs, chacun pour ce qu'il exploite | Gouvernance digitale |
| F. Conformité, tests et catalogue | La cellule de conformité ; les suites de tests par les groupes de travail ; l'homologation avec l'ANCy | Régulateur |
| G. Distribution et GovTech Sandbox | Togo AI Lab, SIN et équipes de réalisation | Comité d'architecture, pour chaque version de la distribution |
| H. Cadre juridique et commande publique | Les juristes de l'ATD, avec la Gouvernance digitale pour les éléments techniques | Directeur général de l'ATD ; les textes réglementaires suivent ensuite la procédure gouvernementale |
| I. Communauté, formation et conduite du changement | Gouvernance digitale, avec les opérateurs | Directeur général de l'ATD |
| J. Extensions sectorielles | Le ministère chef de file du secteur, avec un groupe de travail sectoriel | Comité d'architecture, puis avis conforme du régulateur avant publication |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| GOV-09 | NE DOIT PAS | Une version NE DOIT PAS devenir opposable autrement que par l'acte de publication signé par le régulateur. | Revue | Cadre de spécification |
| GOV-10 | NE DOIT PAS | Le comité NE DOIT PAS déclarer une spécification « Candidate » avant un test sur la GovTech Sandbox ou sur un pilote. | Revue | Cadre de spécification |
| GOV-11 | DOIT | Une spécification qui touche à la sécurité, à l'identité fondamentale ou aux données personnelles DOIT être soumise pour avis à l'ANCy, à l'ANID ou à l'IPDCP avant sa publication. | Revue | Nouveau |
| GOV-12 | DOIT | L'implémentation de référence d'une brique DOIT être désignée sur la base de mesures publiées, issues des bancs d'essai (G7). | Revue | Catalogue |
| GOV-13 | DOIT | Un correctif de sécurité publié en urgence DOIT être confirmé par le comité à sa séance suivante. | Revue | Nouveau |

## L'indépendance de la revue

### Le constat

L'ATD rend les avis conformes et conduit elle-même des projets numériques : sans règle, elle jugerait sa propre conformité.

Ce double rôle tient à la mission de l'ATD, qui réalise des plateformes de l'État et fixe les règles communes à toutes. Il expose à deux risques : une revue plus indulgente pour les projets de l'ATD, ou des règles écrites à la mesure de ses propres plateformes. Les administrations, les éditeurs et les partenaires ont besoin de constater que ni l'un ni l'autre ne se produit.

### Les garanties

La charte place une garantie à chaque étape : qui instruit, qui décide, sur quelle preuve, ce qui est publié, et qui peut contester.

| Garantie | Ce qu'elle prévoit | Risque écarté |
|---|---|---|
| Séparation des fonctions | La cellule de conformité instruit les avis ; elle ne conduit aucun projet et ne rend compte à aucune équipe de projet | Une équipe juge et partie |
| Déport | Un agent public qui a contribué à un projet, à son cahier des charges ou au choix de son produit ne participe pas à son instruction | Un lien personnel avec le projet |
| Même procédure | Un projet de l'ATD suit les mêmes étapes, fournit les mêmes pièces, est jugé sur la même grille et passe les mêmes tests ; il n'existe ni dispense ni procédure allégée | Un traitement de faveur |
| Décision collégiale | Pour un projet de l'ATD, le comité d'architecture arrête l'avis ou la dérogation ; les membres de l'ATD ne votent pas ; le directeur général signe l'avis tel qu'il a été arrêté | Une décision prise au sein de la seule ATD |
| Preuve par les tests | La conformité se prouve d'abord par les suites de tests publiques, qui donnent le même résultat quel que soit le porteur | Une appréciation subjective |
| Publicité | Les avis et dérogations sur les projets de l'ATD sont publiés avec leurs motifs ; un rapport annuel de la régulation compare délais, refus et dérogations entre projets de l'ATD et autres projets | Une indulgence invisible |
| Recours hors de l'ATD | Le recours contre une décision qui porte sur un projet de l'ATD est porté devant le ministre chargé du numérique | Un recours tranché par la partie en cause |
| Contrôle externe | L'application de la charte est revue périodiquement par une entité extérieure à l'ATD ; les audits de sécurité sont conduits avec l'ANCy | Une dérive progressive |

### L'écriture des règles

Le risque existe aussi en amont : une exigence pourrait être écrite pour une plateforme de l'ATD, ou pour le produit d'un éditeur. Quatre règles l'écartent.

| Règle | Ce qu'elle prévoit |
|---|---|
| Une fonction, jamais un produit | Une spécification décrit ce que fait une fonction ; aucun produit n'y est nommé hors de la section « Implémentation de référence », qui ne crée aucune exigence (cadre de spécification, B4, et exigence ARC-06). |
| Un choix de produit sur mesures publiques | L'implémentation de référence est désignée par le comité au vu des bancs d'essai publiés, et peut être remplacée sans modifier les exigences. |
| Des intérêts déclarés partout | La déclaration d'intérêts et le déport valent dans les groupes de travail comme au comité, pour le personnel de l'ATD et des opérateurs comme pour les prestataires. |
| Des commentaires tous traités | Avant de devenir « Candidate », tout texte passe les revues prévues par le processus de spécification (A3) ; chaque commentaire reçoit une réponse écrite, inscrite au registre des commentaires de la version. |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| GOV-14 | NE DOIT PAS | Un agent public qui a contribué à un projet NE DOIT PAS participer à l'instruction de son avis conforme, de sa dérogation ou de sa certification. | Audit | Nouveau |
| GOV-15 | DOIT | Un projet de l'ATD DOIT suivre la même procédure, avec les mêmes pièces, la même grille et les mêmes tests, que celui de toute autre administration. | Audit | Nouveau |
| GOV-16 | DOIT | L'avis conforme ou la dérogation sur un projet de l'ATD DOIT être arrêté par le comité d'architecture, sans vote des membres de l'ATD. | Revue | Nouveau |
| GOV-17 | DOIT | Un avis ou une dérogation rendu sur un projet de l'ATD DOIT être publié avec ses motifs. | Revue | Nouveau |
| GOV-18 | DOIT | Le régulateur DOIT publier chaque année un rapport de la régulation qui distingue les projets de l'ATD des autres projets. | Revue | Nouveau |
| GOV-19 | DEVRAIT | L'application de la charte DEVRAIT être revue tous les deux ans par une entité extérieure à l'ATD. | Audit | Nouveau |
| GOV-20 | DOIT | Chaque commentaire issu d'une revue sur une spécification DOIT recevoir une réponse écrite et publique. | Revue | GovStack |

## Arbitrage et recours

### Les désaccords sur les textes

Un désaccord se règle au niveau le plus proche, et ne remonte qu'avec les positions écrites des parties.

| Niveau | Qui tranche | Quand on y va |
|---|---|---|
| 1. Groupe de travail | Le rapporteur, par consensus | Tout désaccord sur un texte |
| 2. Comité d'architecture | Le comité, à sa séance suivante | Un désaccord persistant dans un groupe, ou entre deux groupes |
| 3. Directeur général de l'ATD | Le directeur général, sur rapport du comité | Un désaccord persistant au comité, ou entre opérateurs |
| 4. Ministre chargé du numérique | Le ministre | Un désaccord entre institutions que le directeur général n'a pas pu régler, ou qui met en cause l'ATD elle-même |

### Les recours contre les décisions du régulateur

Toute décision du régulateur qui touche une administration ou un éditeur peut être contestée, d'abord devant lui, puis hors de lui.

| Décision contestée | Premier recours | Second recours |
|---|---|---|
| Avis conforme défavorable, refus de dérogation | Réexamen par la cellule de conformité au vu de pièces nouvelles, puis par le comité | Directeur général de l'ATD ; ministre chargé du numérique si le projet est porté par l'ATD |
| Refus ou retrait d'une certification | Réexamen par la cellule de conformité au vu d'un nouveau rapport de test | Directeur général de l'ATD ; ministre chargé du numérique si le logiciel est développé par l'ATD ou par un opérateur |
| Dépréciation ou retrait d'une version | Observations écrites au comité avant sa décision | Directeur général de l'ATD |

Les délais et les pièces de chaque recours sont fixés par la procédure d'avis conforme (F6). Ces recours ne privent personne des voies de recours de droit commun.

Par exemple, un avis défavorable rendu sur le dossier patient informatisé du centre hospitalier universitaire (CHU) Sylvanus Olympio est d'abord réexaminé par la cellule de conformité au vu des pièces nouvelles apportées par le ministère de la Santé, puis par le comité ; le directeur général de l'ATD tranche en second recours. Si ce projet était porté par l'ATD, le second recours irait au ministre chargé du numérique.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| GOV-21 | NE DOIT PAS | Un désaccord NE DOIT PAS être porté au niveau supérieur sans les positions écrites des parties. | Revue | Nouveau |
| GOV-22 | DOIT | Un recours contre une décision qui porte sur un projet ou un logiciel de l'ATD ou d'un opérateur DOIT être porté devant le ministre chargé du numérique. | Revue | Nouveau |

## Mise en place et révision

### Mise en place des instances

Les instances sont installées avant la rédaction des premières briques, pour que celles-ci suivent dès le départ le cycle prévu.

| Étape | Ce qui est fait | Par qui |
|---|---|---|
| 1 | Adoption de la charte en version de projet | Directeur général de l'ATD |
| 2 | Création de la cellule de conformité et désignation de ses membres | Directeur général de l'ATD |
| 3 | Désignation des membres du comité d'architecture ; première séance | Institutions représentées ; Gouvernance digitale |
| 4 | Ouverture du registre des décisions et du registre des déclarations d'intérêts | Secrétariat de la TOGOSTACK |
| 5 | Création des premiers groupes de travail, pour les briques et thèmes de la première vague : identité et délégation, médiateur d'échange, base de connaissance, profils de déploiement | Comité d'architecture |
| 6 | Signature de la convention entre opérateurs (H5) | ATD, Togo AI Lab, SIN |

Jusqu'au décret, la charte s'applique comme règle interne de l'ATD et par l'engagement des institutions qui siègent au comité. Le décret lui donnera une base juridique ; la charte sera alors alignée sur son texte.

### Révision de la charte

La charte évolue comme une spécification, avec la même transparence ; elle est adoptée par le directeur général de l'ATD.

| Rubrique | Règle |
|---|---|
| Qui peut proposer | Tout membre du comité, toute institution citée par la charte, toute administration. |
| Comment | Le comité instruit la proposition et la soumet pour avis aux institutions que la charte cite ; il transmet au directeur général un texte accompagné des avis reçus. |
| Garde-fou | Le rôle d'une institution n'est modifié qu'après l'avoir consultée ; une modification qui touche à l'indépendance de la revue est soumise à l'avis du ministre chargé du numérique. |
| Versions | La charte suit la numérotation des spécifications : majeure, mineure, correctif. |
| Réexamen | Au moins une fois par an jusqu'à sa version 1.0, puis tous les deux ans. |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| GOV-23 | DOIT | Toute modification de la charte DOIT être soumise pour avis aux institutions qu'elle cite avant son adoption. | Revue | Nouveau |
| GOV-24 | DOIT | Une modification qui touche à l'indépendance de la revue DOIT être soumise à l'avis du ministre chargé du numérique. | Revue | Nouveau |
