# Terminologie, conventions, glossaire et acronymes

`togostack-glossaire` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Le glossaire de la TOGOSTACK donne à chaque terme commun un seul sens, qui vaut pour toutes les spécifications et pour tous les livrables du catalogue. Une spécification qui emploie l'un de ces termes lui donne ce sens et ne le redéfinit pas ; la section « Terminologie » d'une brique ne garde que les termes propres à la brique.

Il définit plus de deux cents termes, classés en sept thèmes, une liste des sigles et des préfixes de référence, et une correspondance avec le vocabulaire de GovStack. Un index alphabétique, en fin de document, renvoie à chaque terme.

| Vous cherchez… | Où le trouver |
|---|---|
| Ce qu'est la TOGOSTACK, une brique, une spécification, un livrable | Section 2 |
| Qui décide, comment une spécification naît, évolue et change de version | Section 3 |
| Ce que veulent dire DOIT, « intangible », « avis conforme », « vague V1 » | Section 4 |
| Les profils de déploiement, les classes de service, les traces | Section 5 |
| L'usager, le jeton délégué, le registre de référence, le système maître | Section 6 |
| L'agent IA, le connecteur MCP (Model Context Protocol), la passerelle, la validation humaine | Section 7 |
| Les institutions et les plateformes togolaises | Section 8 |
| Un sigle ou un préfixe de référence (SEC-03, GOV-12, DM-…) | Section 9 |
| Le terme GovStack qui correspond à un terme de la TOGOSTACK | Section 10 |
| Deux termes proches à ne pas confondre | Section 1.2 |

Une règle d'écriture prime sur les autres : le mot « agent » ne s'emploie jamais seul. On écrit « agent public » pour la personne qui travaille dans l'administration, et « agent IA » pour le programme qui agit pour une personne.

## Objet et état

Ce document fixe le vocabulaire commun de la TOGOSTACK : la définition des termes employés par plusieurs spécifications, la forme développée des sigles et la correspondance avec les termes de GovStack.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-glossaire` |
| Livrable | A5 du catalogue, Glossaire |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | `togostack-cadre` (identifiants, exigences, versions), `togostack-gouvernance` (instances), `togostack-processus` (états et revues), `togostack-contribuer` (conventions de rédaction), `togostack-decisions` et `togostack-existant`, `togostack-vision` (gouvernement natif IA), `togostack-presentation` (volets de la TOGOSTACK) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Une définition du glossaire fixe le sens d'un mot ; elle ne crée aucune obligation. Les obligations restent dans les spécifications, et la colonne « Référence » renvoie au document qui fonde ou développe chaque terme : le cadre de spécification (Cadre), un livrable du catalogue (A2, B7, F9…), ou une brique (Identité et délégation, Médiateur d'échange).

Les règles propres au glossaire portent le préfixe GLO. Elles s'écrivent comme les exigences du cadre : un niveau (DOIT, NE DOIT PAS, DEVRAIT, PEUT), un énoncé qui reprend ce mot-clé en capitales, un mode de vérification et une origine. Elles figurent à la section 1.3.

## Usage du glossaire

### Lire une entrée

Chaque entrée donne un terme, sa définition en une ou deux phrases, et le document qui la fonde ; les termes d'une même section sont classés par ordre alphabétique.

| Élément | Règle |
|---|---|
| Terme | Le terme est écrit tel qu'il s'emploie dans les spécifications. Un synonyme admis figure entre parenthèses ; un terme qui renvoie à un autre est suivi de « voir ». |
| Définition | Elle commence par le genre auquel le terme appartient, puis dit ce qui le distingue. Un mot défini ailleurs dans le glossaire y garde son sens. |
| Référence | Le document qui fonde le terme ou le développe. « Cadre » désigne le cadre de spécification (B4), les exigences transversales (B5) et le contrat natif IA (B6) ; une lettre suivie d'un chiffre désigne un livrable du catalogue ; « Identité » et « Médiateur » désignent les spécifications des briques Identité et délégation et Médiateur d'échange. |
| Identifiants et exemples | Les identifiants s'écrivent en minuscules et en police à chasse fixe, comme dans le dépôt de référence : `togostack-bb-identite`. Les exemples sont tirés des spécifications déjà rédigées. |

### Termes à ne pas confondre

Plusieurs mots de la TOGOSTACK ont un voisin proche ou un double sens ; le tableau dit, pour chaque paire, ce qui les distingue et comment écrire sans ambiguïté.

| Terme | À ne pas confondre avec | Ce qui les distingue |
|---|---|---|
| Agent public | Agent IA | L'agent public est une personne ; l'agent IA est un programme qui agit pour une personne. Le mot « agent » ne s'emploie jamais seul |
| Brique | Produit ; implémentation de référence | La brique est une fonction décrite par une spécification ; le produit est un logiciel ; l'implémentation de référence est le produit retenu, aujourd'hui, pour réaliser la brique |
| Référentiel national d'architecture (la TOGOSTACK) | Registres et référentiels ; référentiel de certification ; référentiel des standards nationaux | La TOGOSTACK est un ensemble de règles. « Registres et référentiels » est une brique de données. Les deux autres sont des outils de régulation. On précise toujours lequel |
| Catalogue des livrables | Catalogue national des données ; catalogue des logiciels, connecteurs et agents IA conformes ; catalogue des briques | Le premier liste les livrables ; le deuxième, les données de l'État ; le troisième, les logiciels certifiés (F9) ; le dernier est une rubrique du portail. Le mot « catalogue » ne s'emploie pas seul |
| Registre des agents IA | Registre de référence ; registres de gouvernance | Le registre des agents IA est une brique d'IA ; un registre de référence tient des données qui font autorité ; les registres de gouvernance (décisions, commentaires, dérogations, déclarations d'intérêts) tracent des décisions |
| Profil Standard | Classe de service Standard | Le profil dit où et par qui une brique est exploitée ; la classe de service dit son niveau de criticité. On écrit « profil Standard » ou « classe Standard », jamais « Standard » seul |
| Proposition (état) | Proposition de spécification ; demande de modification | L'état est une étape du cycle de vie ; la proposition de spécification est le document qui demande l'ouverture d'un projet ; la demande de modification vise une spécification existante |
| Projet (état) | Projet numérique | L'état Projet est celui d'une spécification en cours de rédaction ; un projet numérique est le système qu'une administration construit ou achète, et qui reçoit un avis conforme |
| Revue (mode de vérification) | Revue d'un texte ; revue d'architecture d'un projet | Le mode de vérification « Revue » est l'examen d'un document par le régulateur ; la revue d'un texte est une relecture du processus de spécification ; la revue d'architecture d'un projet examine le dossier d'un projet numérique |
| Habilitation | Homologation ; certification ; qualification ; avis conforme | On habilite une organisation tierce ; l'Agence nationale de la cybersécurité (ANCy) homologue un système exposé ou sensible ; on homologue aussi un agent IA avant son ouverture ; on certifie un logiciel ou un professionnel ; on qualifie une entreprise ou une solution ; l'Agence Togo Digital (ATD) rend un avis conforme sur un projet |
| Authentification | Autorisation ; autorisation technique | L'authentification établit qui agit ; l'autorisation dit ce qu'il a le droit de faire sur un objet ; l'autorisation technique permet à une application d'appeler un service du médiateur, sans créer aucun droit sur les données |
| Passerelle de modèles et d'outils | Point d'accès des tiers ; médiateur d'échange | La passerelle porte les appels des agents IA aux modèles ; le point d'accès des tiers fait entrer les acteurs extérieurs ; le médiateur porte les échanges entre administrations |
| Opérateur | Exploitant | L'opérateur est une institution chargée de construire et d'exploiter des briques (Togo AI Lab, Société d'infrastructures numériques ou SIN) ; l'exploitant est quiconque fait fonctionner une installation donnée, y compris une administration en profil Standard |
| Donnée classée sensible | Donnée classifiée ; donnée personnelle | La donnée classée sensible l'est par la grille nationale ; la donnée classifiée relève du secret et du profil Confidentiel ; la donnée personnelle est définie par la loi n° 2019-014 du 29 octobre 2019 relative à la protection des données à caractère personnel. Une même donnée peut relever des trois |
| Dépréciée | Retirée | Une version dépréciée reste valable jusqu'à sa date de fin ; une version retirée ne peut plus fonder une conformité |
| Usager | Citoyen ; acteur | L'usager est la personne au nom de qui une action est faite, agent public compris ; le citoyen en est un cas ; l'acteur est ce qui exécute l'action, l'usager ou un agent IA |

### Règles du glossaire

Six règles font qu'un terme garde le même sens partout et que le glossaire évolue comme les spécifications.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| GLO-01 | DOIT | Un terme défini au glossaire DOIT garder ce sens dans toute spécification, sans y être redéfini. | Revue | GovStack ; cadre § 1.4 |
| GLO-02 | DOIT | La section « Terminologie » d'une spécification de brique DOIT se limiter aux termes propres à la brique. | Revue | Cadre § 1.4 |
| GLO-03 | DOIT | Un terme employé avec le même sens par au moins deux spécifications DOIT être défini au glossaire. | Revue | Nouveau |
| GLO-04 | DOIT | Un sigle DOIT être développé à sa première apparition dans un document et figurer à la liste des sigles du glossaire. | Revue | Guide de contribution (A4) |
| GLO-05 | NE DOIT PAS | Le mot « agent » NE DOIT PAS être employé seul ; on écrit « agent public » ou « agent IA ». | Revue | Vision (A1) |
| GLO-06 | DOIT | Le changement du sens d'un terme DOIT produire une version majeure du glossaire ; l'ajout d'un terme produit une version mineure. | Revue | Processus (A3) |

La revue de forme que conduit le secrétariat de la TOGOSTACK sur chaque version de travail vérifie l'application de ces règles.

## La TOGOSTACK et ses livrables

Ces termes disent ce qu'est la TOGOSTACK, de quoi elle est faite et sous quelle forme ses règles sont publiées.

| Terme | Définition | Référence |
|---|---|---|
| Architecture de référence | Schéma d'ensemble de la TOGOSTACK : la pile mutualisée, la pile par administration, la couche d'interfaces et la place de chaque brique | B1 |
| Architecture embarquée | Sous-ensemble minimal de la TOGOSTACK installé sur un matériel léger de terrain : fonctionnement hors connexion, faible débit, alimentation intermittente, petits modèles locaux, synchronisation différée | B12 ; DEP-05 |
| Bac à sable | Voir GovTech Sandbox | G3 |
| Brique | Fonction réutilisable de la TOGOSTACK, définie par ses fonctions clés, ses interfaces et ses exigences, indépendamment du produit qui la réalise. Identifiant `togostack-bb-[nom]` | Cadre § 1.1 ; famille C |
| Cadre de spécification | Spécification qui fixe la façon d'écrire toutes les autres : identifiants, niveaux d'exigence, versions, gabarit de brique. Identifiant `togostack-cadre` | B4 ; Cadre partie 1 |
| Cas d'usage de référence | Parcours réel qui montre comment des briques se combinent pour rendre un service : acteurs, étapes, briques appelées, points de validation humaine. Identifiant `togostack-uc-[nom]` | Famille D ; D1 |
| Catalogue des livrables | Document qui liste les livrables de la TOGOSTACK, répartis en dix familles, et fixe leur ordre de production | Catalogue |
| Contrat d'interface | Description des interfaces de service d'une brique au format OpenAPI ; deuxième pièce du dossier de brique | Cadre § 1.4 ; ARC-01 |
| Contrat natif IA | Ensemble des exigences que toute brique et tout agent IA respectent pour qu'un agent IA puisse utiliser une brique sans intégration spécifique. Identifiant `togostack-cfr-ia` ; exigences IA et AGT | B6 ; Cadre partie 3 |
| État des lieux de l'existant | Inventaire des systèmes publics en production qui remplissent une fonction de brique ou détiennent des données de référence : brique de rattachement de chacun et écarts avec les exigences. Il ne vaut ni audit, ni avis conforme. Identifiant `togostack-existant` | A8 |
| Dépôt de référence | Dépôt de code public où sont tenus, en Markdown, le texte de référence de chaque spécification, ses contrats d'interface, ses tests et ses scripts ; source unique dont le portail et les documents sont tirés | G1 ; A3 § 8 |
| Descripteur pour les agents IA | Troisième pièce du dossier de brique : le connecteur MCP (Model Context Protocol), ses outils et les droits requis, et la carte d'agent IA A2A (protocole Agent2Agent) si la brique héberge un agent IA ; c'est la pièce qui permet à un agent IA d'utiliser la brique | Catalogue, famille C |
| Distribution | Ensemble installable et versionné des implémentations de référence, avec l'installation automatisée de chaque profil de déploiement et une version à support long. Dite aussi distribution de référence ou Distribution TOGOSTACK | G2 ; DEP-07 |
| Dossier de brique | Les sept pièces publiées pour chaque brique : spécification, contrat d'interface, descripteur pour les agents IA, schémas de données, plan et suite de tests, implémentation de référence, guide d'intégration | Catalogue, famille C |
| Émulateur de brique | Version allégée d'une brique, pour développer sans installer la brique complète | G4 |
| Espace sectoriel | Environnement sécurisé, porté par le ministère chef de file d'un secteur, où des acteurs certifiés, publics ou privés, accèdent à des référentiels, à des services partagés et à des données pour l'analyse, chacun sous son régime d'accès. Il assemble les briques du socle ; ce n'est pas une troisième pile | B13 ; famille J |
| Exigences transversales | Exigences communes à toutes les briques, en cinq thèmes : architecture (ARC), sécurité (SEC), données (DAT), qualité (QUA), déploiement (DEP). Identifiant `togostack-cfr` | B5 ; Cadre partie 2 |
| Extension sectorielle | Spécification qui adapte le socle à un secteur : elle hérite de toutes les exigences transversales, peut les durcir, les compléter ou remplacer celles qui sont remplaçables, jamais les contredire. Identifiant `togostack-ext-[secteur]`, par exemple `togostack-ext-sante` | Famille J ; A3 § 6.2 |
| Famille de livrables | Groupe de livrables du catalogue désigné par une lettre, de A (fondations et gouvernance) à J (extensions sectorielles) | Catalogue |
| Gabarit de brique | Plan en treize sections que suit toute spécification de brique, de « Titre et description » à « Tests et autres ressources » | Cadre § 1.4 |
| GovStack | Initiative internationale qui publie des spécifications de briques réutilisables pour les services publics numériques ; référentiel volontaire et neutre vis-à-vis des produits, dont la TOGOSTACK reprend la méthode | A10 ; section 10 |
| GovTech Sandbox | Environnement isolé d'expérimentation et d'intégration qui simule un petit État : administrations fictives, interfaces, kits de développement, données synthétiques, outils de test. Il sert de démonstration, d'implémentation de référence et de support de formation | G3 ; A10 |
| Guide de mise en œuvre | Ensemble des livrables qui disent à une administration quoi faire, et dans quel ordre, pour adopter la TOGOSTACK ; ils ne créent aucune obligation | Famille E |
| Identifiant | Nom unique, jamais réutilisé, d'une spécification : togostack-[type]-[nom], en minuscules, sans accent, avec des tirets. Il désigne une fonction, jamais un produit ; un chiffre précédé d'un tiret est réservé à la version | Cadre § 1.1 |
| Implémentation de référence | Produit, dans une version et une configuration données, qui réalise une brique et sert de modèle aux autres. Décrite à la section 12 du gabarit, elle ne crée aucune exigence et peut être remplacée sans modifier la spécification | Cadre § 1.4 ; A2 § 4.3 |
| Livrable | Document ou ressource que prévoit le catalogue, désigné par la lettre de sa famille et un numéro : A5, B7, G1 | Catalogue |
| Patron de service | Parcours type de l'usager, réutilisable d'un service à l'autre : s'authentifier, signer, suivre une demande, dialoguer avec un agent IA, passer par le canal assisté, le SMS (message court) ou l'USSD (menu par code court) | B11 |
| Pile mutualisée | Ensemble des briques exploitées une seule fois, au niveau national, pour toutes les administrations | B1 |
| Pile par administration | Ensemble des briques qu'une administration exploite pour elle-même, raccordé à la pile mutualisée | B1 |
| Pilote | Premier déploiement réel de la TOGOSTACK, sur quelques cas d'usage et au moins trois profils de déploiement, conçu pour éprouver les spécifications et pour être rejoué dans la GovTech Sandbox. Aussi appelé tranche verticale pilote | Catalogue ; A10 § 2.2 |
| Portail TOGOSTACK | Site public qui présente le catalogue des briques, les spécifications, la documentation et les guides, tirés du dépôt de référence ; il n'est jamais retouché à la main | A10 ; A3 § 8 |
| Socle | Ensemble formé par le cadre, les exigences transversales et les briques, dont héritent les extensions sectorielles | Famille J |
| Spécification | Document normatif de la TOGOSTACK, identifié et versionné, qui énonce des exigences vérifiables. Elle est de cinq types : cadre, exigences transversales, brique, extension sectorielle, cas d'usage | Cadre § 1.1 |
| TOGOSTACK | Référentiel national d'architecture numérique de l'État togolais : des règles publiques, des briques réutilisables et des tests, qui disent comment toute administration construit et achète ses services numériques. Inspirée de GovStack, elle devient opposable par décret ; l'ATD en est le régulateur. Les intitulés de ses volets s'écrivent « TOGOSTACK » : Portail TOGOSTACK, Distribution TOGOSTACK | A10 |
| Volet | Chacune des six composantes de la TOGOSTACK : architecture de référence et spécifications, portail, distribution, GovTech Sandbox, formation et certification, ouverture aux entreprises et aux développeurs | A10 § 1.2 |

## Gouvernance et cycle de vie des spécifications

Ces termes nomment les instances qui décident, les étapes qu'une spécification franchit et la manière dont ses versions se succèdent ; ils reprennent exactement les noms de la charte de gouvernance (A2) et du processus de spécification (A3).

### Instances et rôles

Chaque instance a un seul nom, utilisé partout, et chaque décision une seule instance qui en répond.

| Terme | Définition | Référence |
|---|---|---|
| Cellule de conformité | Équipe de la Gouvernance digitale de l'ATD qui instruit les avis conformes, les dérogations et les certifications, tient les registres de conformité et conduit ou commande les audits. Elle ne conduit aucun projet | A2 § 2.2 ; GOV-03 |
| Comité d'architecture | Instance qui veille à la cohérence de la TOGOSTACK : elle accepte les propositions, crée les groupes de travail, déclare les textes Candidate, recommande leur publication, fixe les valeurs techniques communes, désigne les implémentations de référence et arrête les avis sur les projets de l'ATD. Présidée par le responsable de la Gouvernance digitale | A2 § 2.3 |
| Contributeur | Toute personne ou organisation qui commente un texte, signale une erreur, demande une modification ou propose une spécification | A4 § 1 |
| Fonctions de l'ATD | Les trois fonctions que l'ATD exerce dans la TOGOSTACK, confiées à des équipes distinctes : Conformité (cellule de conformité), Architecture (Gouvernance digitale, hors cellule de conformité), Produit (équipes de projet et de produit) | A2 § 2.2 |
| Groupe de travail | Groupe ouvert, créé par le comité d'architecture pour une brique ou un thème, qui rédige la spécification et la fait vivre après sa publication ; animé par un rapporteur. Un groupe de travail sectoriel rédige une extension sectorielle | A2 § 2.4 |
| Matrice de décision | Tableau de la charte qui donne, pour chaque décision, l'instance qui en répond (A), celle qui la prépare (R), celles qui sont consultées (C) et celles qui sont informées (I) | A2 § 3.2 |
| Opérateur | Institution chargée de construire et d'exploiter des briques et leur implémentation de référence : le Togo AI Lab et la SIN, selon la convention entre opérateurs (H5) | A2 § 2.1 |
| Rapporteur | Personne désignée par le comité d'architecture pour animer un groupe de travail : il tient la plume, accorde la qualité de membre, intègre les demandes de son groupe et présente le texte au comité | A2 § 2.4 ; GOV-08 |
| Régulateur | Autorité qui publie le référentiel, rend les avis conformes, accorde les dérogations, certifie et tient les registres : l'ATD, dont le directeur général signe les actes | A2 § 2.1 |
| Secrétariat de la TOGOSTACK | Service tenu par la Gouvernance digitale qui fait fonctionner les instances : il tient le dépôt de référence et ses droits d'écriture, prépare les séances du comité, tient le registre des décisions et celui des déclarations d'intérêts, publie les notes de version et la feuille de route | A2 § 2.5 |

### Décisions, registres et garanties

Toute décision est écrite, motivée et inscrite dans un registre ; ces termes nomment les outils qui le permettent.

| Terme | Définition | Référence |
|---|---|---|
| Arbitrage | Règlement d'un désaccord sur un texte au niveau le plus proche : groupe de travail, puis comité d'architecture, directeur général de l'ATD, ministre chargé du numérique. Un désaccord ne remonte qu'avec les positions écrites des parties | A2 § 5.1 ; GOV-21 |
| Déclaration d'intérêts | Déclaration que fait tout membre d'un groupe de travail ou du comité d'architecture avant de siéger, et qu'il met à jour chaque année ; inscrite au registre des déclarations d'intérêts | A2 ; GOV-06 |
| Déport | Retrait d'une personne de toute délibération ou instruction qui porte sur un produit, un projet ou un marché dans lequel elle a un intérêt, ou auquel elle a contribué | A2 § 4.2 ; GOV-07, GOV-14 |
| Recours | Contestation d'une décision du régulateur, d'abord devant lui, puis devant le directeur général de l'ATD, ou devant le ministre chargé du numérique quand la décision porte sur un projet ou un logiciel de l'ATD ou d'un opérateur | A2 § 5.2 ; GOV-22 |
| Registre des commentaires | Tableau tenu pour chaque version d'une spécification : une ligne par commentaire, avec la réponse du groupe de travail et la suite donnée | A3 § 3.2 |
| Fiche de décision | Fiche du registre des décisions, numérotée DA-nn, qui décrit une décision d'architecture : contexte, options, choix, date, auteur, instance compétente. Son état est Ouverte, Proposée, Arrêtée ou Remplacée ; une décision n'est jamais effacée, une nouvelle fiche la remplace et la cite | A7 |
| Registre des décisions | Registre où toute décision d'une instance est inscrite avec sa date, ses motifs et les options écartées : une fiche pour chaque décision d'architecture, une ligne de journal pour chaque décision courante. Tenu par le secrétariat de la TOGOSTACK. Identifiant `togostack-decisions` | A7 ; GOV-02 |
| Suite donnée | Réponse portée au registre des commentaires : accepté, accepté en partie, refusé, reporté, hors champ | A3 § 3.2 |

### Cycle de vie

Une spécification passe par six états ; un état s'attache à une version, et seule une version publiée est opposable.

| Terme | Définition | Référence |
|---|---|---|
| Candidate | État d'une version dont le texte est complet, relu et testé sur la GovTech Sandbox ou sur un pilote, et qui n'attend plus que sa publication. Le comité d'architecture la déclare | A3 § 2.1 |
| Classé sans suite | Sort d'une proposition refusée ou d'un projet abandonné, décidé par le comité d'architecture par une décision motivée | A3 § 2.3 ; PRO-06 |
| Commentaire | Avis écrit sur un endroit précis d'une spécification, cité par sa référence ; il reçoit une réponse écrite et publique, inscrite au registre des commentaires | A4 § 2.2 ; GOV-20 |
| Correctif de sécurité urgent | Version publiée sans attendre la séance du comité pour corriger une faille grave : testée sur la GovTech Sandbox, publiée par un acte, puis confirmée par le comité à sa séance suivante. Le détail de la faille n'est publié qu'après la correction des systèmes touchés | A3 § 6.1 ; GOV-13 |
| Demande de fusion | Proposition, dans le dépôt de référence, du texte modifié qui met en œuvre une demande de modification ; son titre cite la référence de la demande | A4 § 2.3 ; CTB-05 |
| Demande de modification | Demande écrite d'un seul changement d'une spécification : motif, éléments touchés, texte proposé, effet sur la version, sur la conformité et sur l'existant. Référence DM-[spécification]-[numéro], par exemple DM-bb-identite-0007 | A4 § 3.1 ; CTB-04 |
| Dépréciée | État d'une version qu'une version plus récente remplace ; elle reste valable et opposable jusqu'à sa date de fin | A3 § 2.1 |
| État | Étape du cycle de vie d'une version : Proposition, Projet, Candidate, Publiée, Dépréciée, Retirée | Cadre § 1.3 ; A3 § 2.1 |
| Projet | État d'une version que le groupe de travail rédige ; le texte change d'une version de travail à l'autre et n'est pas opposable | A3 § 2.1 |
| Proposition | État d'un besoin de spécification, ou d'évolution d'une spécification, déposé par un contributeur ; aucun texte n'est encore rédigé | A3 § 2.1 |
| Proposition de spécification | Document qui demande au comité d'architecture d'ouvrir un projet : besoin, recouvrement avec l'existant, équivalent GovStack, dépendances, systèmes en place, premier usage, composition du groupe | A4 § 3.2 |
| Publiée | État d'une version citée par l'acte de publication, numérotée 1.0.0 ou au-delà, qui s'impose à partir de sa date d'effet. Elle n'est plus jamais modifiée | A3 § 2.1 ; PRO-02 |
| Retirée | État d'une version qui ne peut plus fonder une conformité ; elle reste consultable dans les archives du dépôt | A3 § 2.1 ; PRO-30 |
| Revue | Relecture d'un texte par une équipe qui ne l'a pas écrit. Six revues : de forme (secrétariat), par les pairs (groupes voisins), de testabilité (cellule de conformité), spécialisées (ANCy, Agence nationale d'identification ou ANID, Instance de protection des données à caractère personnel ou IPDCP), épreuve (opérateur de la GovTech Sandbox ou du pilote), d'architecture (comité) | A3 § 3.1 |

### Versions

La numérotation à trois chiffres est celle de GovStack ; le chiffre qui change dit à chaque utilisateur s'il a quelque chose à faire.

| Terme | Définition | Référence |
|---|---|---|
| Changement cassant | Changement qui peut casser une intégration existante : exigence DOIT ajoutée, retirée ou réécrite, interface modifiée, modèle de données à migrer. Il impose une version majeure | Cadre § 1.3 ; A3 § 4.1 |
| Date d'effet | Date, fixée par l'acte de publication, à partir de laquelle une version publiée s'impose | A3 § 5.3 |
| Date de fin | Date, fixée par l'acte de publication, jusqu'à laquelle une version dépréciée reste valable et servie ; au moins douze mois après la publication de la version suivante pour une version majeure | A3 § 5.1 ; PRO-17 |
| Étiquette de version | Marque posée dans le dépôt de référence sur chaque version, qui porte son identifiant et son numéro : `togostack-bb-identite-1`.0.0 | A3 § 8 ; PRO-28 |
| Note de migration | Document publié avec toute version majeure : ce qui change, qui est touché, comment migrer, combien de temps les deux versions coexistent, calendrier | A3 § 4.4 ; PRO-14 |
| Notes de version | Ce que change une version publiée, pourquoi, et quel chiffre a bougé ; elles sont reprises dans les notes de version et la feuille de route de la TOGOSTACK | A3 § 4.5 ; A6 |
| Numéro de version | Numéro à trois chiffres, majeur.mineur.correctif, porté par toute version d'une spécification. Une exigence n'a pas de version propre : si elle change, toute la spécification change de version | Cadre § 1.3 |
| Version corrective | Version dont seul le troisième chiffre change : correction sans effet visible, coquille, référence mise à jour. Exemple : 1.4.2 vers 1.4.3 | Cadre § 1.3 |
| Version de travail | Version non publiée : 0.x.y pendant la première rédaction, puis numéro visé suivi de « -projet.n » ou de « -candidate.n » pour une évolution, par exemple 2.0.0-projet.3. Elle ne peut être citée dans un marché | A3 § 4.3 ; PRO-13 |
| Version majeure | Version dont le premier chiffre change parce que le changement est cassant ; elle est publiée avec une note de migration. Exemple : 1.4.2 vers 2.0.0 | Cadre § 1.3 |
| Version mineure | Version dont le deuxième chiffre change : ajout compatible, exigence DEVRAIT ou PEUT, valeur supplémentaire, précision. Une installation conforme le reste. Exemple : 1.4.2 vers 1.5.0 | Cadre § 1.3 |

## Exigences, conformité et régulation

Ces termes disent comment une règle s'écrit, comment on prouve qu'on la respecte et ce que l'opposabilité change pour les projets et les marchés publics.

### Écrire une exigence

Une exigence énonce une seule obligation, en une phrase, avec son niveau, sa portée, son mode de vérification et son origine.

| Terme | Définition | Référence |
|---|---|---|
| Audit | Mode de vérification : un contrôle est mené sur l'installation, avec l'ANCy pour la sécurité et avec l'IPDCP pour les données personnelles | Cadre § 1.2 |
| DEVRAIT | Mot-clé normatif, écrit en capitales : recommandation. On peut s'en écarter en le justifiant dans le rapport de conformité. Équivalent GovStack : RECOMMENDED | Cadre § 1.2 |
| DOIT | Mot-clé normatif, écrit en capitales : obligation, opposable une fois la spécification publiée ; s'en écarter exige une dérogation écrite du régulateur. Équivalent GovStack : REQUIRED | Cadre § 1.2 |
| Exigence | Énoncé d'une seule obligation, en une phrase, qui dit comment on la vérifie ; une exigence qu'on ne sait pas vérifier n'est pas publiée | Cadre § 1.2 |
| Exigence fonctionnelle | Comportement attendu d'une brique, numéroté FR et rattaché à une fonction clé | Cadre § 1.4 |
| Exigence transversale propre | Exigence d'une brique, numérotée CFR, qui étend ou remplace une exigence transversale en la citant ; aucune ne répète `togostack-cfr` | Cadre § 1.2 et § 1.4 |
| Extensible | Portée d'une exigence qu'une brique ou une extension peut durcir : passer de DEVRAIT à DOIT, fixer une valeur plus stricte. Portée proposée par défaut (DA-13), hors exigences DOIT et NE DOIT PAS des thèmes Sécurité et IA | Cadre § 1.2 |
| Fonction clé | Capacité qu'offre une brique, décrite sans produit, avec sa valeur, ses acteurs et ses limites ; numérotée KF. Ce n'est pas une exigence | Cadre § 1.4 |
| Intangible | Portée d'une exigence qu'une brique ou une extension ne peut pas modifier. Il est proposé que, par défaut, les exigences DOIT et NE DOIT PAS des thèmes Sécurité (SEC) et IA (IA, AGT) le soient (DA-13) | Cadre § 1.2 |
| Mode de vérification | Preuve qu'une exigence est respectée : Test, Revue ou Audit. Toute exigence DOIT d'une brique a au moins un test ou une preuve associée | Cadre § 1.2 |
| Mot-clé normatif | Mot écrit en capitales qui donne sa force à une exigence : DOIT, NE DOIT PAS, DEVRAIT, NE DEVRAIT PAS ou PEUT. Il figure dans la colonne Niveau et dans l'énoncé, et seulement dans un texte normatif ; écrit en minuscules, il n'a aucune valeur normative | Cadre § 1.2 |
| NE DEVRAIT PAS | Mot-clé normatif, écrit en capitales : pratique déconseillée. On peut s'en écarter en le justifiant dans le rapport de conformité. Équivalent RFC 2119 : SHOULD NOT | Cadre § 1.2 |
| NE DOIT PAS | Mot-clé normatif, écrit en capitales : interdiction, opposable une fois la spécification publiée ; s'en écarter exige une dérogation écrite du régulateur. Toute interdiction s'écrit ainsi. Équivalent RFC 2119 : MUST NOT | Cadre § 1.2 |
| Niveau d'exigence | Force d'une exigence, écrite en capitales dans la colonne Niveau et dans l'énoncé : DOIT, NE DOIT PAS, DEVRAIT, NE DEVRAIT PAS ou PEUT. SANS OBJET est un statut d'application | Cadre § 1.2 |
| Origine | Source d'une exigence ou d'une règle : GovStack, un principe ou une règle du cadre de référence, une décision, un autre livrable, ou « Nouveau » pour une règle propre à la TOGOSTACK | Cadre partie 2 |
| PEUT | Mot-clé normatif, écrit en capitales : option ; aucune justification n'est demandée. Équivalent GovStack : OPTIONAL | Cadre § 1.2 |
| Portée | Ce qu'une brique ou une extension sectorielle peut faire d'une exigence transversale dont elle hérite : rien (intangible), la durcir (extensible), la remplacer ou la déclarer SANS OBJET (remplaçable) | Cadre § 1.2 |
| Référence d'exigence | Code d'une exigence : un thème de trois lettres et un numéro, SEC-03. Elle se cite avec l'identifiant du document et un croisillon : `togostack-cfr#SEC-03`, ou avec la version : `togostack-cfr-0`.1.0#SEC-03. Un numéro retiré n'est jamais réattribué | Cadre § 1.1 et § 1.2 |
| Remplaçable | Portée d'une exigence qu'une brique ou une extension peut remplacer ou déclarer SANS OBJET, en citant l'exigence d'origine. Une exigence n'est remplaçable que si elle le dit | Cadre § 1.2 |
| Revue | Mode de vérification : un document fourni est examiné par le régulateur. Voir aussi la revue d'un texte, section 3.3 | Cadre § 1.2 |
| SANS OBJET | Statut d'application d'une exigence qui ne s'applique pas dans un profil ou une extension donnés, par décision écrite ; il ne sert jamais de niveau. Équivalent GovStack : INAPPLICABLE | Cadre § 1.2 |
| Test | Mode de vérification : un test automatisé de la suite de conformité réussit | Cadre § 1.2 |
| Valeur à fixer | Valeur non encore décidée, écrite « valeur à fixer par » suivi de l'instance compétente plutôt qu'un chiffre inventé : « durée de conservation : valeur à fixer par le comité d'architecture » | A4 § 4.3 |

### Prouver la conformité

La conformité se prouve d'abord par des tests publics, qui donnent le même résultat quel que soit le porteur du projet.

| Terme | Définition | Référence |
|---|---|---|
| Auto-évaluation | Rapport que l'administration ou l'éditeur transmet au régulateur sur sa propre conformité, selon un formulaire commun | F5 |
| Avis conforme | Décision du régulateur qui constate qu'un projet numérique public respecte la TOGOSTACK, rendue avant sa mise en service. Une fois le décret adopté, un projet est tenu de l'obtenir ou de bénéficier d'une dérogation | F6 ; A2 ; A10 |
| Catalogue des logiciels, connecteurs et agents IA conformes | Liste publique des logiciels, connecteurs MCP et agents IA certifiés, avec le niveau atteint et le rapport de test | F9 |
| Certification | Décision du régulateur qui reconnaît qu'un logiciel, un connecteur, un agent IA, un acteur tiers ou un professionnel satisfait aux conditions fixées, au vu de tests ; elle a une durée de validité et peut être retirée | F10 ; A2 |
| Conformité | Respect, par un système, un logiciel ou un projet, des exigences d'une version publiée, ou d'une version dépréciée jusqu'à sa date de fin | Famille F ; A3 § 5.1 |
| Dérogation | Autorisation écrite et motivée du régulateur de s'écarter d'une exigence DOIT, pour une durée limitée ; inscrite au registre des dérogations | Cadre § 1.2 ; F8 ; H7 |
| Homologation de sécurité | Décision de l'ANCy qui autorise la mise en service d'un système exposé ou sensible au vu de ses risques de sécurité | F7 ; A2 § 2.1 |
| Niveau de conformité | Degré de conformité atteint par un logiciel ou une installation : « compatible », ou « conforme » lorsque toutes les exigences DOIT sont respectées | F1 |
| Qualification | Reconnaissance de l'aptitude d'une entreprise, d'un intégrateur ou d'une solution numérique à intervenir sur la TOGOSTACK | A10 § 1.2 |
| Rapport de test | Résultat publié de l'exécution d'une suite de tests sur une brique, un logiciel ou une installation | F4 ; F9 |
| Suite de tests | Ensemble de tests automatisés publics, rejouables sans outil propriétaire, qui vérifient les exigences et les interfaces d'une brique (par brique) ou une installation complète (par profil) | F2 ; F3 ; QUA-08 |

### Opposabilité et existant

La TOGOSTACK devient obligatoire par un décret et des actes de publication ; les systèmes déjà en production la rejoignent selon un calendrier.

| Terme | Définition | Référence |
|---|---|---|
| Acte de publication | Acte signé par le directeur général de l'ATD, sur recommandation du comité d'architecture, qui désigne les versions publiées et leur date d'effet, la vague d'application des exigences nouvelles, les versions dépréciées et leur date de fin, les versions retirées. Seul acte qui rend une version opposable | H2 ; A3 § 5.3 |
| Clause type de marché | Clause technique d'un marché public qui cite les identifiants des spécifications et le niveau de conformité exigé | H3 |
| Décret | Texte qui rend opposables le cadre et la procédure d'avis conforme, sans citer de version technique ; c'est l'acte de publication qui désigne les versions | H1 |
| Opposable | Se dit d'une version qui s'impose aux projets et aux marchés publics : une version publiée, désignée par l'acte de publication, à partir de sa date d'effet | A3 § 5.3 ; GOV-09 |
| Politique de mise en conformité de l'existant | Document qui fixe, pour les systèmes en production, les écarts relevés par l'état des lieux, les délais par vague, le maintien temporaire des systèmes en place et le calendrier de mise en conformité | F11 |
| Rapport de la régulation | Rapport annuel du régulateur qui compare délais, refus et dérogations entre les projets de l'ATD et les autres projets | GOV-18 |
| Registre des dérogations | Liste des dérogations accordées, avec leur motif et leur échéance | F8 |
| Registre national des systèmes d'information | Inventaire des applications, infrastructures et données de l'État, avec leurs dépendances, leurs risques et leur niveau de conformité | A10 § 1.7 |
| Revue d'architecture d'un projet | Examen du dossier d'architecture d'un projet numérique et de ses choix technologiques, au stade de la conception ; tout nouveau projet de l'ATD y est soumis | A10 § 1.7 |
| Trajectoire de mise en conformité | Calendrier propre à un système en production pour atteindre les exigences ; son existence ne vaut pas conformité | F11 ; A1 |
| Vague d'application | Délai après lequel une exigence DOIT devient opposable à un système déjà en production : V0 dès la publication, V1 douze mois après, V2 vingt-quatre mois après, comptés depuis la date d'effet de la version qui a introduit l'exigence. Un système nouveau respecte tout dès sa mise en service | Cadre § 1.2 ; A3 § 5.2 |

## Architecture, déploiement et exploitation

Une brique offre les mêmes interfaces quel que soit son lieu d'exécution ; ces termes décrivent ces interfaces, les quatre profils de déploiement et ce qui préserve la continuité du service.

### Interfaces et échanges

Une brique se définit par ses interfaces : c'est ce qui la rend remplaçable.

| Terme | Définition | Référence |
|---|---|---|
| API | Interface de programmation par laquelle une brique expose ses fonctions à d'autres systèmes ; décrite au format OpenAPI 3 ou par renvoi à une norme publique, et versionnée | ARC-01 ; ARC-05 |
| Échange entre administrations | Appel ou transfert de données entre systèmes de deux administrations différentes ; il passe par le médiateur d'échange. Un échange interne à une administration n'est pas tenu d'y passer | ARC-03 ; Médiateur § 2.2 |
| Événement | Message au format commun par lequel une brique signale un changement d'état, publié par le médiateur d'échange | ARC-13 |
| Format commun | Forme partagée par toutes les briques : encodage UTF-8, dates ISO 8601 en temps universel, identifiants uniques stables ; format commun des erreurs, des traces et des événements | ARC-08 ; ARC-10 |
| Interface de service | Point d'accès minimal d'une brique, décrit en OpenAPI : méthodes, paramètres, codes de réponse, exigences liées ; section 6 du gabarit | Cadre § 1.4 |
| Interface ordinaire | Interface par laquelle une personne utilise une fonction, à l'écran ou au guichet, par opposition au connecteur offert aux agents IA ; toute fonction offerte à un agent IA y reste accessible | IA-08 |
| Point d'accès des tiers | Entrée distincte du domaine interadministrations par laquelle un acteur extérieur à l'administration accède à la stack : réseau dédié, en VPN ou SD-WAN, et TLS mutuel | ARC-04 ; ARC-11 |
| TLS mutuel | Authentification TLS du serveur et du client, chacun par son certificat | ARC-11 |

### Profils de déploiement

Les quatre profils ne changent que le lieu d'exécution et l'exploitant ; une administration change de profil sans refaire ses agents IA ni sa base de connaissance.

| Terme | Définition | Référence |
|---|---|---|
| Cloisonnement | Séparation des données de chaque administration dans les instances partagées du profil Hébergé | DEP-03 |
| Confidentiel | Profil des systèmes qui traitent des données classifiées : aucune donnée classifiée ne sort de l'installation, et les traces restent sur place | B7 ; DEP-06 |
| Exploitant | Équipe ou organisation qui fait fonctionner une installation : installation, mises à jour, sauvegarde, supervision, support | E6 |
| Hébergé | Profil des petites administrations et des communes : l'administration utilise des instances partagées où ses données sont cloisonnées et n'exploite rien sur place | B7 ; DEP-03 |
| Instance partagée | Installation d'une brique utilisée par plusieurs administrations, chacune dans son espace cloisonné | DEP-03 |
| Niveau central | Ensemble des services exploités au niveau national pour toutes les administrations. Quand il est injoignable, les briques locales d'une administration continuent de fonctionner ; seuls les échanges avec lui sont suspendus | QUA-05 |
| Périphérie | Profil des sites isolés, à connexion ou alimentation instables : le service est rendu hors connexion, puis resynchronisé sans perte | B7 ; DEP-08 |
| Profil de déploiement | Manière d'installer et d'exploiter une brique selon l'administration qui l'utilise : Hébergé, Standard, Confidentiel ou Périphérie. Les interfaces sont identiques dans tous les profils | B7 ; DEP-01, DEP-02 |
| Standard | Profil des administrations dotées d'une équipe informatique : l'administration exploite sa propre pile, raccordée aux briques communes | B7 |
| Variante embarquée | Comportement d'une brique dans l'architecture embarquée ; chaque spécification la décrit ou déclare qu'il n'y en a pas | DEP-05 ; B12 |

### Exploitation et résilience

Une panne du niveau central ralentit une administration sans l'arrêter, et chaque action reste traçable.

| Terme | Définition | Référence |
|---|---|---|
| Classe de service | Niveau de criticité que déclare une brique : Critique, Importante ou Standard. Il fixe la redondance, les délais de correctifs et les objectifs de reprise | QUA-01 ; B9 |
| Journal | Ensemble des traces d'une brique, au format commun, protégé contre toute modification par scellement ou stockage en écriture seule, et conservé pendant la durée fixée pour chaque type d'événement | SEC-08, SEC-13, SEC-14 |
| Observabilité | Capacité à suivre l'état de santé, les mesures et les traces d'une brique au format commun | QUA-06 |
| Supervision | Suivi continu de la disponibilité et des performances des services, avec alertes et détection des anomalies | B9 |
| Trace | Enregistrement laissé par chaque accès ou action : qui, pour qui, quoi, quand, avec quel résultat. Pour un agent IA : l'agent IA, l'usager, l'outil et les données consultées | SEC-08 ; IA-05 |
| Version à support long | Version de la distribution maintenue plus longtemps que les autres, pour les administrations qui ne peuvent pas suivre chaque version | QUA-10 ; G2 |

## Identité, droits et données

Ces termes disent qui agit, pour qui, avec quels droits, et comment les données sont possédées, classées et servies.

### Identité et droits

Aucune brique ne gère sa propre identité, et chacune vérifie les droits à chaque appel, sur l'identité de l'usager final.

| Terme | Définition | Référence |
|---|---|---|
| Acteur | Ce qui exécute une action : l'usager lui-même, ou un agent IA qui agit pour lui | Identité § 3 |
| Acteur tiers | Organisation extérieure à l'administration, publique ou privée (clinique, éditeur, entreprise), admise après habilitation à utiliser la stack ou un espace sectoriel ; dite acteur certifié dans un espace sectoriel. Synonyme : organisation tierce | Catalogue ; SEC-04 |
| Agent public | Personne qui travaille dans une administration. Le mot « agent » seul n'est pas employé | A1 ; GLO-05 |
| Annuaire source | Annuaire où le compte d'un agent public est créé et supprimé | Identité § 3 |
| Authentification | Preuve de l'identité d'une personne, d'un système ou d'un agent IA ; elle est déléguée à la brique Identité et délégation | SEC-01 |
| Autorisation | Décision de ce qu'un usager ou un agent IA a le droit de faire sur un objet donné ; prise par la brique Autorisations fines et par chaque brique pour ses propres données, à chaque appel | SEC-03 ; Identité § 1 |
| Autorisation technique | Permission accordée à une application d'appeler un service ou une opération par le médiateur d'échange. Elle ne vaut ni base légale, ni convention de partage, ni consentement | Médiateur § 3 |
| Chaîne de délégation | Suite des identités qui ont agi, de l'usager à l'agent IA puis à ses sous-agents IA ; le jeton de chaque sous-agent IA la conserve en entier, sans élargir les droits | Identité FR-17 |
| Citoyen | Personne qui s'adresse à l'administration pour une démarche et s'authentifie par l'e-ID | Identité § 1 |
| Compte technique | Compte utilisé par un système, et non par une personne ; il n'a que les droits nécessaires à sa fonction et ne sert jamais à vérifier les droits d'un usager | SEC-03 ; SEC-09 |
| Délégation | Acte par lequel un usager laisse un agent IA agir en son nom, dans un périmètre et pour une durée donnés | Identité § 3 |
| Fédération | Mise en relation de plusieurs fournisseurs d'identité, qui permet à l'usager de s'authentifier une seule fois pour toutes les briques | Identité KF6 |
| Habilitation des tiers | Enrôlement, certification et révocation d'une organisation tierce, de ses utilisateurs, de ses logiciels et de ses agents IA, qui leur ouvre le point d'accès des tiers ; brique `togostack-bb-habilitation` | Catalogue ; SEC-04 |
| Identité déléguée | Identité sous laquelle un agent IA agit pour un usager : celle de l'usager, portée par un jeton délégué qui nomme aussi l'agent IA | IA-03 ; Identité FR-14 |
| Identité fondamentale | Identité civile d'une personne et son identifiant unique, enrôlés et tenus par l'ANID dans l'e-ID ; la brique Identité et délégation ne la gère pas | Identité § 1 |
| Jeton | Preuve d'identité signée et à durée limitée qu'un appelant présente à une brique | Identité § 3 |
| Jeton délégué | Jeton qui nomme à la fois l'usager et l'agent IA qui agit pour lui ; ses droits sont au plus l'intersection de ceux de l'usager et du périmètre de l'agent IA | Identité § 3 ; FR-15 |
| Jeton lié | Jeton rattaché à la clé ou au certificat de son détenteur, inutilisable par quelqu'un d'autre | Identité § 3 ; IA-12 |
| Niveau de garantie | Degré de confiance dans une authentification, sur l'échelle faible, substantiel, élevé | Identité § 3 |
| Population | Catégorie d'appelant reconnue par la brique Identité et délégation : agent public, citoyen, organisation tierce, système ou agent IA | Identité § 1 |
| Système | Brique ou application qui appelle une autre brique sans intervention d'une personne | Identité § 3 |
| Usager | Personne au nom de qui une action est faite : agent public, citoyen ou utilisateur d'une organisation tierce | Identité § 3 |

### Données et connaissance

Chaque donnée a un propriétaire, un classement et un seul lieu de référence ; un agent IA ne s'appuie que sur une donnée dont on sait d'où elle vient.

| Terme | Définition | Référence |
|---|---|---|
| Accès d'urgence | Accès aux données d'une personne sans son accord préalable, dans une situation d'urgence, toujours tracé | Catalogue, famille C |
| Archivage électronique | Conservation à long terme des documents qui ne changent plus : durées de conservation, sort final, preuve d'intégrité, restitution. Il se distingue de la gestion électronique des documents (GED), qui porte les documents en cours de travail | Catalogue ; DAT-10 |
| Base de connaissance | Ensemble des connaissances validées des administrations, indexées et servies avec leur source aux personnes et aux agents IA ; fédérée, son index et ses métadonnées remontent au niveau national. Brique `togostack-bb-connaissance` | DAT-11 ; AGT-07 |
| Catalogue national des données | Inventaire des données de l'État : ce qui existe, à qui cela appartient, comment c'est classé ; tout produit de données y est déclaré. Tenu par la brique Catalogue et gouvernance des données | DAT-05 |
| Connaissance | Document ou contenu de l'administration, comme un texte, une procédure ou une réponse type, servi par la base de connaissance ; publiée seulement après validation par le responsable données de son producteur, avec la fiche de métadonnées commune et un thème de la taxonomie nationale | DAT-02 ; DAT-03 |
| Consentement | Accord de la personne, recueilli et vérifié avant l'accès à ses données lorsqu'il est requis ; brique `togostack-bb-consentement` | DAT-08 |
| Donnée classée sensible | Donnée que la grille nationale de classification range parmi les données sensibles ; elle est chiffrée au repos et hébergée au Togo | SEC-06 ; DAT-12 |
| Donnée classifiée | Donnée protégée au titre du secret, que seul le profil Confidentiel traite | DEP-06 |
| Donnée de référence | Donnée qui fait autorité sur les personnes, les entreprises, les territoires ou les nomenclatures ; elle est lue dans son registre de référence | DAT-07 |
| Donnée personnelle | Donnée relative à une personne physique identifiée ou identifiable, au sens de la loi n° 2019-014 du 29 octobre 2019 ; hébergée au Togo, sauf dérogation | DAT-08 ; DAT-12 |
| Fiche de métadonnées commune | Description normalisée que porte toute connaissance publiée : producteur, date, classement, thème | DAT-02 ; B10 |
| Grille nationale de classification | Échelle commune qui classe toute donnée selon sa sensibilité | DAT-04 ; B10 |
| Lac de données | Espace qui collecte les données des domaines et publie leurs produits de données ; brique `togostack-bb-donnees` | Catalogue, famille C |
| Producteur | Administration qui produit une donnée ou un document ; elle en est le propriétaire désigné | DAT-01 |
| Produit de données | Ensemble de données d'un domaine, publié par son producteur pour être réutilisé et déclaré au catalogue national des données | DAT-05 ; E8 |
| Registre de référence | Système où une donnée de référence est tenue et lue ; une copie locale est permise si elle est datée et rafraîchie. Les registres de référence relèvent de la brique Registres et référentiels | DAT-07 |
| Remontée au niveau national | Transmission au niveau national de l'index et des métadonnées des connaissances, et des seuls contenus validés et de portée générale | DAT-11 ; DAT-14 |
| Responsable données | Personne désignée par une administration pour valider ses connaissances avant publication, déclarer ses produits de données et les classer | DAT-03 ; E8 |
| Sort final | Destination d'un document à l'échéance de sa durée de conservation : versement à l'archivage ou destruction | DAT-10 |
| Système maître | Seul système qui fait référence pour un type de document ou de donnée ; les autres systèmes y renvoient | DAT-06 |
| Taxonomie nationale | Classement thématique commun auquel toute connaissance publiée est rattachée | DAT-02 ; B10 |

## Intelligence artificielle

Ces termes décrivent les agents IA, ce que les briques leur offrent et les garde-fous qui les encadrent ; le contrôle est dans le système, pas dans le modèle.

| Terme | Définition | Référence |
|---|---|---|
| Action irréversible | Effet d'un outil qui ne peut pas être annulé, comme signer, payer ou notifier une décision ; il déclenche une validation humaine que l'agent IA ne peut pas contourner | IA-02 ; IA-04 |
| Agent IA | Programme qui agit pour une personne, en appelant des modèles et des outils, avec au plus les droits qu'elle lui délègue ; ou sous sa propre identité pour une tâche sans usager. Il est inscrit au registre des agents IA avec un propriétaire, un périmètre et des outils déclarés | A1 ; Identité § 3 ; AGT-01 |
| Banc d'évaluation des modèles | Dispositif qui mesure la qualité des modèles en français, en éwé, en kabiyè et dans les autres langues nationales, et conduit des campagnes de test de sûreté | G8 |
| Carte d'agent IA A2A | Description signée d'un agent IA, au format du protocole A2A, que publie la brique qui l'héberge, pour que d'autres agents IA puissent l'appeler | IA-10 |
| Concepteur d'agents IA et de serveurs MCP | Brique qui offre deux ateliers : la conception des agents IA, et celle des connecteurs MCP qui leur donnent accès aux applications | Catalogue, famille C |
| Connecteur MCP | Serveur au protocole MCP par lequel une brique ou une application offre ses fonctions aux agents IA sous forme d'outils. Chaque brique en publie un seul, qui agit avec l'identité déléguée de l'usager. Synonyme : serveur MCP | IA-01 ; IA-03 |
| Consigne | Instruction donnée à un agent IA par son concepteur ou par un connecteur. Tout contenu lu par un agent IA est traité comme une donnée, jamais comme une consigne | IA-11 ; AGT-08 |
| Fonction fermée aux agents IA | Fonction qu'une brique refuse aux agents IA, comme une signature ou une sanction ; chaque spécification de brique en donne la liste dans sa section 7 | Cadre § 1.4 ; A1 |
| Garde-fou | Mécanisme inscrit dans le système qui limite un risque de l'IA quelle que soit la réponse du modèle : droits délégués, plafonds, traces, validation humaine, source citée | A1 ; B8 |
| Gouvernement natif IA | Doctrine selon laquelle l'État conçoit ses services pour que des agents IA puissent y agir au nom des usagers et des agents publics, avec des droits délégués, des traces et une validation humaine : l'IA prépare, l'humain décide | A1 |
| Homologation d'un agent IA | Autorisation d'ouvrir un agent IA à ses usagers, après vérification de son inscription au registre, de son périmètre, de ses plafonds et de la base de connaissance sur laquelle il s'appuie | AGT-05 ; E4 |
| Jeu d'essai | Ensemble de cas sur lesquels un agent IA est réévalué avant tout changement de modèle ou de consignes | AGT-11 |
| Modèle | Programme d'IA entraîné qui produit du texte, de la voix ou une autre sortie ; il est appelé par la passerelle et peut être remplacé sans modifier l'agent IA | AGT-02 ; AGT-06 |
| Modèle local | Modèle de petite taille exécuté sur place, notamment dans l'architecture embarquée | B12 |
| Natif IA | Se dit d'un service ou d'une brique conçu pour que des agents IA puissent l'utiliser par une interface décrite et publiée, avec des droits délégués, des traces et une validation humaine. S'oppose à « dématérialisé », qui numérise un circuit sans le repenser | A1 |
| Observabilité de l'IA | Suivi de chaque agent IA en exploitation : traçabilité, coûts, performances, dans la supervision centralisée ; assurée par la brique Observabilité et sûreté de l'IA | B9 ; `togostack-bb-surete` |
| Outil | Fonction d'une brique offerte à un agent IA par un connecteur MCP, décrite en français : objet, paramètres et effet, classé en lecture, écriture ou action irréversible | IA-02 |
| Passerelle de modèles et d'outils | Brique par laquelle passe tout appel d'un agent IA à un modèle ; le modèle se remplace ainsi sans modifier l'agent IA. Dite passerelle nationale ; seul le profil Confidentiel peut y déroger | AGT-02 ; `togostack-bb-passerelle` |
| Périmètre | Ensemble des outils et des données qu'un agent IA est déclaré pouvoir utiliser au registre des agents IA | AGT-01 ; Identité FR-15 |
| Plafonds | Limites d'étapes, de sous-agents IA et de dépense par demande qu'un agent IA ne peut pas dépasser | AGT-04 |
| Propriétaire d'un agent IA | Administration ou personne qui répond d'un agent IA, déclarée au registre des agents IA | AGT-01 |
| Registre des agents IA | Brique où tout agent IA est inscrit avant sa mise en service, avec son propriétaire, son périmètre et ses outils | AGT-01 ; `togostack-bb-registre` |
| Sous-agent IA | Agent IA lancé par un autre agent IA pour une partie de sa tâche ; il n'a jamais plus de droits que l'agent IA qui l'a lancé | AGT-03 |
| Sûreté de l'IA | Ensemble des mesures qui empêchent un système d'IA de causer un dommage : garde-fous, tests des modèles et des agents IA, plafonds, validation humaine | B8 |
| Validation humaine | Étape où un agent public approuve, dans le moteur de workflow, une action irréversible préparée par un agent IA ; une décision qui affecte les droits d'un usager est prise et motivée par un agent public | IA-04 ; AGT-12 |

## Institutions et plateformes

Ces termes nomment les institutions qui portent, exploitent ou contrôlent la TOGOSTACK, et les plateformes togolaises déjà en service qu'elle rattache à ses briques.

### Institutions

L'ATD est le régulateur ; les autres institutions exploitent la TOGOSTACK, la contrôlent dans leur domaine ou l'appliquent.

| Terme | Définition | Référence |
|---|---|---|
| Administration | Toute entité publique qui applique la TOGOSTACK : ministère, établissement public, collectivité, commune | A2 § 2.1 |
| ANCy | Agence nationale de la cybersécurité : fixe les règles de sécurité, homologue les systèmes exposés ou sensibles, conduit les audits de sécurité | A2 § 2.1 |
| ANID | Agence nationale d'identification : opère l'identité fondamentale, l'e-ID ; consultée sur toute spécification qui y touche | A2 § 2.1 |
| ATD | Agence Togo Digital : régulateur de la TOGOSTACK ; elle publie le référentiel, rend les avis conformes, accorde les dérogations, certifie, et pilote l'architecture de référence | A2 § 2.1 |
| Directeur général de l'ATD | Autorité qui signe les actes du régulateur, dont l'acte de publication, adopte la charte de gouvernance et tranche les désaccords qui lui sont portés | A2 |
| Éditeur, intégrateur, prestataire | Entreprises qui produisent, assemblent ou mettent en œuvre des logiciels pour l'État ; ils contribuent aux groupes de travail, font certifier leurs logiciels et leurs professionnels, et ne siègent pas au comité d'architecture | A2 § 2.1 ; GOV-05 |
| Gouvernance digitale | Direction de l'ATD qui pilote l'architecture de référence, les spécifications et la régulation ; elle tient le secrétariat de la TOGOSTACK et abrite la cellule de conformité | A2 § 2.2 |
| IPDCP | Instance de protection des données à caractère personnel : contrôle l'application de la loi n° 2019-014 ; consultée sur les exigences qui touchent aux données personnelles, elle ne vote dans aucune instance de la TOGOSTACK | A2 § 2.1 |
| Ministère chef de file | Ministère qui porte un espace sectoriel et rédige l'extension sectorielle de son secteur | Famille J ; A3 § 6.2 |
| Ministre chargé du numérique | Membre du Gouvernement qui porte le projet de décret ; dernier niveau d'arbitrage, et instance de recours contre les décisions qui portent sur un projet de l'ATD | A2 § 5 |
| SIN | Société d'infrastructures numériques : opérateur des infrastructures d'hébergement et de réseau sur lesquelles reposent les instances partagées | A2 § 2.1 |
| Togo AI Lab | Opérateur qui construit et exploite des briques et leur implémentation de référence, notamment pour l'IA, et contribue à la distribution et à la GovTech Sandbox | A2 § 2.1 |

### Plateformes en service

La TOGOSTACK ne remplace pas ces plateformes : elle rattache chacune à une brique, en fait l'implémentation de référence quand elle répond aux exigences, et fixe sa trajectoire de mise en conformité quand elle s'en écarte.

| Terme | Définition | Référence |
|---|---|---|
| e-ID | Système d'identité numérique des personnes, opéré par l'ANID ; source de l'identité fondamentale des citoyens. Rattaché à la brique Identité et délégation pour l'authentification | Identité § 1 ; A10 |
| GNDAD | Guichet national des démarches administratives digitalisé : guichet en ligne des usagers pour leurs démarches administratives ; rattaché à la brique Guichet et workflow et aux patrons de service | A10 § 1.6 |
| GouvCheck | Plateforme de vérification de l'authenticité des documents officiels, par attestations vérifiables ; implémentation de référence proposée pour la brique Portefeuille et attestations vérifiables | A8 ; A10 § 1.6 |
| PDAAP | Programme de digitalisation accéléré de l'administration publique, et sa plateforme de démarches en ligne : conception, publication et instruction des démarches ; implémentation candidate de la brique Guichet et workflow | A8 ; A10 § 1.6 |
| RSIA | Réseau sécurisé inter-administrations : échange de données entre administrations, sur un modèle fédéré, adossé à l'infrastructure à clés publiques (PKI) nationale ; implémentation de référence de la brique Médiateur d'échange. Son existence ne vaut pas certification | A10 § 1.6 ; Médiateur |
| Service Public | Point d'entrée de l'usager vers les services publics, sur le web, le mobile et la messagerie (service-public.gouv.tg) ; rattaché à la brique Guichet et workflow et aux patrons de service | A10 § 1.6 |

## Sigles et préfixes de référence

Un sigle est développé à sa première apparition dans chaque document (GLO-04) ; les tableaux ci-dessous donnent sa forme développée ou, à défaut, ce qu'il désigne.

### Sigles

Les sigles des institutions et des plateformes sont définis à la section 8 ; ils figurent aussi ici pour la recherche.

| Sigle | Forme développée ou sens |
|---|---|
| A2A | Agent2Agent : protocole ouvert d'échange entre agents IA |
| AGT | Préfixe des exigences que respecte tout agent IA (contrat natif IA) |
| ANCy | Agence nationale de la cybersécurité |
| ANID | Agence nationale d'identification |
| API | Interface de programmation d'application |
| ATD | Agence Togo Digital |
| DIAL | Digital Impact Alliance, l'une des organisations fondatrices de GovStack |
| DPoP | Preuve de possession (Demonstrating Proof of Possession), RFC 9449 : lie un jeton à la clé de son détenteur |
| DSI | Directeur ou direction des systèmes d'information |
| e-ID | Identité numérique des personnes, opérée par l'ANID |
| FHIR | Fast Healthcare Interoperability Resources : standard d'échange de données de santé imposé pour l'extension santé |
| GED | Gestion électronique des documents |
| GIZ | Coopération technique allemande, l'une des organisations fondatrices de GovStack |
| GNDAD | Guichet national des démarches administratives digitalisé |
| IA | Intelligence artificielle ; aussi préfixe des exigences que toute brique offre aux agents IA |
| IPDCP | Instance de protection des données à caractère personnel |
| ISO 8601 | Norme internationale d'écriture des dates et des heures |
| JWKS | Jeu de clés publiques au format JSON (JavaScript Object Notation), qui sert à vérifier localement la signature d'un jeton |
| MCP | Model Context Protocol : protocole ouvert par lequel un agent IA appelle les outils d'une application |
| OAuth 2.0 | Norme de délégation d'accès, appliquée selon la RFC 9700 |
| OpenAPI | Format standard de description des interfaces de programmation ; version 3 ou supérieure |
| OpenID Connect | Couche d'identité au-dessus d'OAuth 2.0, pour la connexion des personnes |
| PCA, PRA | Plan de continuité d'activité, plan de reprise d'activité |
| PDAAP | Programme de digitalisation accéléré de l'administration publique |
| PKCE | Mécanisme de protection du code d'autorisation OAuth (Proof Key for Code Exchange), obligatoire dans la TOGOSTACK |
| PKI | Infrastructure à clés publiques : délivre et gère les certificats |
| RFC | Request for Comments : norme publiée par l'IETF, citée par son numéro (RFC 9700) |
| RSIA | Réseau sécurisé inter-administrations |
| SD-WAN | Réseau étendu défini par logiciel ; l'une des deux formes admises du réseau dédié des tiers |
| SIG | Système d'information géographique ; brique Information géographique (`togostack-bb-sig`) |
| SIN | Société d'infrastructures numériques |
| SMS | Message court sur téléphone mobile ; canal de suivi et de notification des démarches |
| TLS | Transport Layer Security : protocole de chiffrement des échanges |
| UIT | Union internationale des télécommunications, l'une des organisations fondatrices de GovStack |
| USSD | Service de messages interactifs accessible depuis tout téléphone mobile, sans connexion internet ; canal des démarches simples |
| UTF-8 | Encodage commun des caractères dans tous les échanges |
| VPN | Réseau privé virtuel ; l'une des deux formes admises du réseau dédié des tiers |
| WCAG 2.1 | Règles d'accessibilité des contenus web ; niveau AA visé pour les interfaces destinées à l'usager |

### Préfixes de référence

Chaque règle ou pièce numérotée de la TOGOSTACK porte un préfixe qui dit d'où elle vient ; un numéro retiré n'est jamais réattribué.

| Préfixe | Ce qu'il numérote | Document |
|---|---|---|
| ARC | Exigences transversales d'architecture et d'interfaces | `togostack-cfr`, § 2.1 |
| SEC | Exigences transversales de sécurité et d'identité | `togostack-cfr`, § 2.2 |
| DAT | Exigences transversales de données et de connaissance | `togostack-cfr`, § 2.3 |
| QUA | Exigences transversales de qualité, de résilience et d'exploitation | `togostack-cfr`, § 2.4 |
| DEP | Exigences transversales de déploiement et de profils | `togostack-cfr`, § 2.5 |
| IA | Exigences du contrat natif IA pour toute brique | `togostack-cfr-ia`, § 3.1 |
| AGT | Exigences du contrat natif IA pour tout agent IA | `togostack-cfr-ia`, § 3.2 |
| FR | Exigences fonctionnelles d'une brique | Chaque spécification de brique |
| CFR | Exigences transversales propres d'une brique | Chaque spécification de brique |
| KF | Fonctions clés d'une brique | Chaque spécification de brique |
| GOV | Règles de gouvernance | `togostack-gouvernance` (A2) |
| PRO | Règles du processus de spécification | `togostack-processus` (A3) |
| CTB | Règles de contribution | `togostack-contribuer` (A4) |
| GLO | Règles du glossaire | `togostack-glossaire` (A5) |
| REG | Règles de tenue du registre des décisions | `togostack-decisions` (A7) |
| EXI | Règles de l'état des lieux de l'existant | `togostack-existant` (A8) |
| DA | Fiches du registre des décisions : DA-nn | `togostack-decisions` (A7) |
| DM | Demandes de modification : DM-[spécification]-[numéro] | Dépôt de référence |
| V0, V1, V2 | Vagues d'application des exigences aux systèmes existants | Cadre § 1.2 |
| S-01 à S-12 | Les douze spécifications techniques prévues pour 2027, réparties entre les livrables du catalogue | A10 § 2.1 |
| A1 à J3 | Livrables du catalogue : lettre de la famille, puis numéro | Catalogue des livrables |

## Correspondance avec GovStack

La TOGOSTACK écrit en français les notions qu'elle reprend de GovStack ; le tableau donne le terme anglais correspondant, pour lire les sources et citer leurs pages.

| Terme TOGOSTACK | Terme GovStack | Remarque |
|---|---|---|
| Brique | Building Block | Identifiant `togostack-bb-[nom]`, sur le modèle govstack-bb-[nom] |
| Exigences transversales | Cross-Cutting Requirements | `togostack-cfr`, sur le modèle govstack-cfr |
| Exigence fonctionnelle | Functional Requirement | Numérotée FR |
| Fonction clé | Key Digital Functionality | Numérotée KF |
| Terminologie | Terminology | Section 3 du gabarit |
| Interface de service | Service API | Section 6 du gabarit |
| Structures de données | Data Structures | Section 9 du gabarit |
| DOIT, NE DOIT PAS, DEVRAIT, NE DEVRAIT PAS, PEUT ; SANS OBJET | REQUIRED, RECOMMENDED, OPTIONAL ; INAPPLICABLE | Niveaux d'exigence |
| Groupe de travail | Working Group | La TOGOSTACK y ajoute le rapporteur et la déclaration d'intérêts |
| Médiateur d'échange | Information Mediator | `togostack-bb-mediateur` |
| Identité et délégation | Identity | Pour l'authentification et la fédération ; l'identité fondamentale relève de l'e-ID |
| Consentement | Consent | `togostack-bb-consentement` |
| Registres et référentiels | Digital Registries | `togostack-bb-referentiels` |
| Guichet et workflow | Registration, Workflow | Porte aussi la planification (Scheduler) |
| Signature électronique | E-Signature | `togostack-bb-signature` |
| Information géographique | GIS | `togostack-bb-sig` |
| Paiements | Payments | `togostack-bb-paiement` |
| Messagerie et notifications | Messaging | `togostack-bb-messagerie` |
| Portefeuille et attestations vérifiables | Wallet | `togostack-bb-portefeuille` |
| Spécifications, cadre et cas d'usage | GovSpecs | Familles A à D |
| GovTech Sandbox | Sandbox (GovTest) | G3 à G6 |
| Guide de mise en œuvre | Implementation Playbook (GovLearn) | Famille E |
| Contrôle de conformité, catalogue des logiciels conformes | Compliance, GovMarket | Famille F ; la TOGOSTACK y adosse l'avis conforme |

Trois notions n'ont pas d'équivalent dans GovStack : le contrat natif IA et les briques d'IA, la force obligatoire portée par un régulateur (avis conforme, acte de publication, décret), et les profils de déploiement avec l'architecture embarquée.

## Index alphabétique

Chaque terme défini renvoie à la section du glossaire où figure sa définition.

A  Accès d'urgence (6.2) · Acte de publication (4.3) · Acteur (6.1) · Acteur tiers (6.1) · Action irréversible (7) · Administration (8.1) · Agent IA (7) · Agent public (6.1) · ANCy (8.1) · ANID (8.1) · Annuaire source (6.1) · API (5.1) · Arbitrage (3.2) · Architecture de référence (2) · Architecture embarquée (2) · Archivage électronique (6.2) · ATD (8.1) · Audit (4.1) · Authentification (6.1) · Auto-évaluation (4.2) · Autorisation (6.1) · Autorisation technique (6.1) · Avis conforme (4.2)

B  Bac à sable (2) · Banc d'évaluation des modèles (7) · Base de connaissance (6.2) · Brique (2)

C  Cadre de spécification (2) · Candidate (3.3) · Carte d'agent IA A2A (7) · Cas d'usage de référence (2) · Catalogue des livrables (2) · Catalogue des logiciels, connecteurs et agents IA conformes (4.2) · Catalogue national des données (6.2) · Cellule de conformité (3.1) · Certification (4.2) · Chaîne de délégation (6.1) · Changement cassant (3.4) · Citoyen (6.1) · Classe de service (5.3) · Classé sans suite (3.3) · Clause type de marché (4.3) · Cloisonnement (5.2) · Comité d'architecture (3.1) · Commentaire (3.3) · Compte technique (6.1) · Concepteur d'agents IA et de serveurs MCP (7) · Confidentiel (5.2) · Conformité (4.2) · Connaissance (6.2) · Connecteur MCP (7) · Consentement (6.2) · Consigne (7) · Contrat d'interface (2) · Contrat natif IA (2) · Contributeur (3.1) · Correctif de sécurité urgent (3.3)

D  Date d'effet (3.4) · Date de fin (3.4) · Déclaration d'intérêts (3.2) · Décret (4.3) · Délégation (6.1) · Demande de fusion (3.3) · Demande de modification (3.3) · Déport (3.2) · Dépôt de référence (2) · Dépréciée (3.3) · Dérogation (4.2) · Descripteur pour les agents IA (2) · DEVRAIT (4.1) · Directeur général de l'ATD (8.1) · Distribution (2) · DOIT (4.1) · Donnée classée sensible (6.2) · Donnée classifiée (6.2) · Donnée de référence (6.2) · Donnée personnelle (6.2) · Dossier de brique (2)

E  e-ID (8.2) · Échange entre administrations (5.1) · Éditeur, intégrateur, prestataire (8.1) · Émulateur de brique (2) · Espace sectoriel (2) · État (3.3) · État des lieux de l'existant (2) · Étiquette de version (3.4) · Événement (5.1) · Exigence (4.1) · Exigence fonctionnelle (4.1) · Exigence transversale propre (4.1) · Exigences transversales (2) · Exploitant (5.2) · Extensible (4.1) · Extension sectorielle (2)

F  Famille de livrables (2) · Fédération (6.1) · Fiche de décision (3.2) · Fiche de métadonnées commune (6.2) · Fonction clé (4.1) · Fonction fermée aux agents IA (7) · Fonctions de l'ATD (3.1) · Format commun (5.1)

G  Gabarit de brique (2) · Garde-fou (7) · GNDAD (8.2) · GouvCheck (8.2) · Gouvernance digitale (8.1) · Gouvernement natif IA (7) · GovStack (2) · GovTech Sandbox (2) · Grille nationale de classification (6.2) · Groupe de travail (3.1) · Guide de mise en œuvre (2)

H  Habilitation des tiers (6.1) · Hébergé (5.2) · Homologation d'un agent IA (7) · Homologation de sécurité (4.2)

I  Identifiant (2) · Identité déléguée (6.1) · Identité fondamentale (6.1) · Implémentation de référence (2) · Instance partagée (5.2) · Intangible (4.1) · Interface de service (5.1) · Interface ordinaire (5.1) · IPDCP (8.1)

J  Jeton (6.1) · Jeton délégué (6.1) · Jeton lié (6.1) · Jeu d'essai (7) · Journal (5.3)

L  Lac de données (6.2) · Livrable (2)

M  Matrice de décision (3.1) · Ministère chef de file (8.1) · Ministre chargé du numérique (8.1) · Mode de vérification (4.1) · Modèle (7) · Modèle local (7) · Mot-clé normatif (4.1)

N  Natif IA (7) · NE DEVRAIT PAS (4.1) · NE DOIT PAS (4.1) · Niveau central (5.2) · Niveau d'exigence (4.1) · Niveau de conformité (4.2) · Niveau de garantie (6.1) · Note de migration (3.4) · Notes de version (3.4) · Numéro de version (3.4)

O  Observabilité (5.3) · Observabilité de l'IA (7) · Opérateur (3.1) · Opposable (4.3) · Origine (4.1) · Outil (7)

P  Passerelle de modèles et d'outils (7) · Patron de service (2) · PDAAP (8.2) · Périmètre (7) · Périphérie (5.2) · PEUT (4.1) · Pile mutualisée (2) · Pile par administration (2) · Pilote (2) · Plafonds (7) · Point d'accès des tiers (5.1) · Politique de mise en conformité de l'existant (4.3) · Population (6.1) · Portail TOGOSTACK (2) · Portée (4.1) · Producteur (6.2) · Produit de données (6.2) · Profil de déploiement (5.2) · Projet (3.3) · Proposition (3.3) · Proposition de spécification (3.3) · Propriétaire d'un agent IA (7) · Publiée (3.3)

Q  Qualification (4.2)

R  Rapport de la régulation (4.3) · Rapport de test (4.2) · Rapporteur (3.1) · Recours (3.2) · Référence d'exigence (4.1) · Registre de référence (6.2) · Registre des agents IA (7) · Registre des commentaires (3.2) · Registre des décisions (3.2) · Registre des dérogations (4.3) · Registre national des systèmes d'information (4.3) · Régulateur (3.1) · Remontée au niveau national (6.2) · Remplaçable (4.1) · Responsable données (6.2) · Retirée (3.3) · Revue (3.3) · Revue (4.1) · Revue d'architecture d'un projet (4.3) · RSIA (8.2)

S  SANS OBJET (4.1) · Secrétariat de la TOGOSTACK (3.1) · Service Public (8.2) · SIN (8.1) · Socle (2) · Sort final (6.2) · Sous-agent IA (7) · Spécification (2) · Standard (5.2) · Suite de tests (4.2) · Suite donnée (3.2) · Supervision (5.3) · Sûreté de l'IA (7) · Système (6.1) · Système maître (6.2)

T  Taxonomie nationale (6.2) · Test (4.1) · TLS mutuel (5.1) · Togo AI Lab (8.1) · TOGOSTACK (2) · Trace (5.3) · Trajectoire de mise en conformité (4.3)

U  Usager (6.1)

V  Vague d'application (4.3) · Valeur à fixer (4.1) · Validation humaine (7) · Variante embarquée (5.2) · Version à support long (5.3) · Version corrective (3.4) · Version de travail (3.4) · Version majeure (3.4) · Version mineure (3.4) · Volet (2)
