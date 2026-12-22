# Registre des décisions d'architecture

`togostack-decisions` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Le registre des décisions d'architecture garde la trace de chaque choix structurant de la TOGOSTACK : ce qui a été décidé, pourquoi, par qui, à quelle date, et quelles options ont été écartées. Une administration, un éditeur ou un auditeur y retrouve le fondement d'une règle ; le comité d'architecture n'y tranche jamais deux fois la même question.

Le registre compte 38 décisions. Chacune a une fiche, et chaque fiche a un état.

| État | Nombre | Ce que cela veut dire |
|---|---|---|
| Arrêtée | 8 | Le choix est fait ; il s'applique aux travaux en cours |
| Proposée | 15 | Un livrable en projet retient une option ; elle attend la validation de l'instance compétente |
| Ouverte | 15 | Les options sont connues ; aucun choix n'est fait |

Une décision n'est jamais effacée : quand elle change, une nouvelle fiche la remplace et la cite. Le registre montre ainsi l'état présent de l'architecture et le chemin qui y a mené.

## Objet et état

Ce document tient le registre des décisions d'architecture de la TOGOSTACK. Il fixe la forme d'une fiche, les états d'une décision et les règles de tenue du registre, puis inscrit les décisions prises ou posées depuis la première rédaction du cadre de spécification (B4).

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-decisions` |
| Livrable | A7 du catalogue, Registre des décisions d'architecture |
| Version | 1.0.0 |
| État | Publiée |
| Mise à jour | 22 décembre 2026 ; validé (V1) |
| Tenu par | Le secrétariat de la TOGOSTACK, à la Gouvernance digitale de l'Agence Togo Digital (ATD) |
| S'appuie sur | `togostack-gouvernance` (instances et matrice de décision), `togostack-processus` (états et délais), `togostack-cadre` (exigences et valeurs à fixer), catalogue des livrables |

Les obligations propres à la tenue du registre portent le préfixe REG. Elles s'écrivent comme les exigences du cadre de spécification (B4) : un niveau (DOIT, NE DOIT PAS, DEVRAIT, PEUT), un énoncé qui reprend ce mot-clé en capitales, un mode de vérification et une origine.

## La tenue du registre

### Ce que le registre contient

Le registre a deux parties : des fiches pour les décisions d'architecture, et un journal pour les décisions courantes des instances.

| Partie | Ce qu'elle contient |
|---|---|
| Les décisions d'architecture | Un choix qui engage plusieurs briques, le cadre de spécification ou la gouvernance ; une valeur que les exigences laissent à fixer ; le sort fait à une brique de GovStack ; la désignation d'une implémentation de référence. Chacune reçoit une fiche numérotée DA-nn. |
| Les décisions courantes | L'acceptation d'une proposition, la création d'un groupe de travail, la désignation d'un rapporteur, chaque passage d'état d'une spécification, la confirmation d'un correctif urgent. Chacune tient sur une ligne du journal : date, instance, objet, référence de la séance. |

Les avis conformes, les dérogations et les certifications ont leurs propres registres, tenus par la cellule de conformité ; le registre des décisions ne les reprend pas. Le journal s'ouvre avec l'installation des instances (charte, § 6.1).

### La fiche de décision

Toute fiche a la même forme, inspirée des registres de décisions d'architecture en usage dans les projets logiciels.

| Rubrique | Contenu |
|---|---|
| Numéro et titre | DA-nn, puis le choix en une ligne ; une décision ouverte est titrée par sa question |
| État et date | Ouverte, Proposée, Arrêtée ou Remplacée, avec la date du dernier changement |
| Domaine | Gouvernance, processus, architecture, sécurité, données, IA, identité, santé, déploiement, exploitation, outillage ou catalogue |
| Auteur | L'instance ou l'entité qui a pris la décision, ou le document qui l'a posée ou proposée |
| Instance compétente | Celle qui en répond selon la matrice de décision de la charte (A2, § 3.2) |
| Contexte | Le problème à résoudre et les contraintes, sans anticiper le choix |
| Options | Au moins deux options réelles, y compris celles qui sont écartées, chacune avec son effet |
| Choix | L'option retenue ou proposée ; « Aucun à ce jour » pour une décision ouverte |
| Motifs et conséquences | Pourquoi ce choix, et ce qu'il entraîne ; pour une décision ouverte, ce qui en dépend |
| Références | Exigences, règles, livrables et autres fiches liés |

### Les états d'une décision

Une décision passe par quatre états au plus ; seul l'état « Arrêtée » engage les travaux.

| État | Sens | Ce qui la fait changer |
|---|---|---|
| Ouverte | La question est posée ; les options sont décrites ; aucun choix n'est fait | Un livrable retient une option, ou l'instance compétente tranche |
| Proposée | Un livrable en projet retient une option | L'instance compétente valide le livrable ou tranche autrement |
| Arrêtée | Le choix est fait par l'instance compétente ou, avant l'installation des instances, par la Gouvernance digitale de l'ATD | Une décision ultérieure la remplace |
| Remplacée | Une fiche plus récente la remplace ; la fiche reste au registre, avec un renvoi | Aucun : l'état est définitif |

### Inscrire une décision

Une décision suit cinq étapes, de la question posée à sa publication.

| Étape | Ce qui est fait | Par qui |
|---|---|---|
| 1. Ouvrir | La question est déposée, avec son contexte ; le secrétariat lui attribue un numéro | Tout contributeur, selon le guide de contribution (A4) |
| 2. Instruire | Les options sont décrites, avec leurs effets ; les institutions concernées sont consultées | Le rapporteur du groupe de travail concerné, ou la Gouvernance digitale |
| 3. Décider | L'option est retenue, avec ses motifs | L'instance compétente |
| 4. Inscrire | La fiche passe à l'état Arrêtée, avec la date, l'auteur et la référence de la séance | Le secrétariat de la TOGOSTACK |
| 5. Publier | La fiche est publiée sur le portail ; les spécifications touchées sont mises à jour par une nouvelle version | Le secrétariat ; les groupes de travail |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| REG-01 | DOIT | Chaque décision d'architecture DOIT avoir une fiche, numérotée DA-nn ; un numéro n'est jamais réattribué. | Revue | Nouveau |
| REG-02 | DOIT | Une fiche DOIT indiquer l'instance compétente que désigne la matrice de décision de la charte de gouvernance (A2). | Revue | Charte (GOV-01) |
| REG-03 | DOIT | Une fiche arrêtée DOIT indiquer sa date, son auteur, ses motifs et les options écartées. | Revue | Charte (GOV-02) |
| REG-04 | NE DOIT PAS | Une fiche arrêtée NE DOIT PAS être modifiée ni supprimée ; une décision qui change fait l'objet d'une nouvelle fiche, qui cite celle qu'elle remplace. | Audit | Nouveau |
| REG-05 | DOIT | Une fiche ouverte ou proposée qui conditionne une spécification DOIT être inscrite à l'ordre du jour du comité avant que cette spécification soit déclarée Candidate. | Revue | Cadre |
| REG-06 | DOIT | Le journal du registre DOIT recevoir chaque passage d'état d'une spécification et chaque décision courante d'une instance. | Revue | Processus (PRO-04) |
| REG-07 | DOIT | Le registre DOIT être tenu dans le dépôt de référence (G1), une fiche par fichier, et publié sur le portail. | Test | Charte |
| REG-08 | DOIT | Une fiche DOIT présenter au moins deux options réelles, chacune avec son effet. | Revue | Nouveau |

## Index des décisions

L'index donne chaque décision avec son état ; les fiches suivent, groupées par état.

| N° | Décision | Domaine | État | Date |
|---|---|---|---|---|
| DA-01 | FHIR (Fast Healthcare Interoperability Resources), format d'échange des données de santé | Santé | Arrêtée | 26/11/2026 |
| DA-02 | Accès des acteurs extérieurs à l'administration | Sécurité et interopérabilité | Arrêtée | 26/11/2026 |
| DA-03 | L'ATD, régulateur de la TOGOSTACK | Gouvernance | Arrêtée | 14/12/2026 |
| DA-04 | Présidence du comité d'architecture | Gouvernance | Arrêtée | 14/12/2026 |
| DA-05 | Maintien d'une version majeure dépréciée | Processus | Arrêtée | 14/12/2026 |
| DA-06 | Délais d'examen des propositions et des correctifs | Processus | Arrêtée | 14/12/2026 |
| DA-07 | Présentation de la TOGOSTACK séparée de la doctrine | Catalogue | Arrêtée | 14/12/2026 |
| DA-38 | L'agriculture, deuxième extension sectorielle | Agriculture | Arrêtée | 15/12/2026 |
| DA-08 | Composition et règles du comité d'architecture | Gouvernance | Proposée | 14/12/2026 |
| DA-09 | Séparation des fonctions au sein de l'ATD | Gouvernance | Proposée | 14/12/2026 |
| DA-10 | Recours contre les décisions du régulateur | Gouvernance | Proposée | 14/12/2026 |
| DA-11 | Six états du cycle de vie et instance de chacun | Processus | Proposée | 26/11/2026 |
| DA-12 | Forme des identifiants et numérotation des versions | Processus | Proposée | 26/11/2026 |
| DA-13 | Exigences de sécurité et d'IA intangibles par défaut | Architecture | Proposée | 26/11/2026 |
| DA-14 | La règle décrit une fonction, le produit n'en est que l'implémentation | Architecture | Proposée | 26/11/2026 |
| DA-15 | Reprise des spécifications de GovStack | Architecture | Proposée | 14/12/2026 |
| DA-16 | Source unique des textes dans le dépôt de référence | Outillage | Proposée | 14/12/2026 |
| DA-17 | Porteurs des familles de livrables | Gouvernance | Proposée | 14/12/2026 |
| DA-18 | Application aux systèmes déjà en production | Conformité | Proposée | 26/11/2026 |
| DA-19 | Périmètre des briques | Architecture | Proposée | 26/11/2026 |
| DA-20 | La brique E-Marketplace de GovStack est écartée | Architecture | Proposée | 26/11/2026 |
| DA-21 | La santé, première extension sectorielle | Santé | Proposée | 26/11/2026 |
| DA-22 | Implémentations de référence des briques Identité et Médiateur | Architecture | Proposée | 26/11/2026 |
| DA-23 | Autorité qui délivre et révoque les certificats des tiers | Sécurité | Ouverte | 26/11/2026 |
| DA-24 | Paramètres de chiffrement en transit | Sécurité | Ouverte | 26/11/2026 |
| DA-25 | Durée de conservation des journaux | Sécurité et données | Ouverte | 26/11/2026 |
| DA-26 | Délais d'application des correctifs et des versions | Sécurité et exploitation | Ouverte | 26/11/2026 |
| DA-27 | Intervalle des tests de restauration | Exploitation | Ouverte | 26/11/2026 |
| DA-28 | Format commun des traces | Exploitation et IA | Ouverte | 26/11/2026 |
| DA-29 | Grille nationale de classification des données | Données | Ouverte | 26/11/2026 |
| DA-30 | Plafonds par défaut d'un agent IA | IA | Ouverte | 26/11/2026 |
| DA-31 | Version de FHIR et profils imposés | Santé | Ouverte | 26/11/2026 |
| DA-32 | Architecture embarquée et profil Périphérie | Déploiement | Ouverte | 26/11/2026 |
| DA-33 | Ce qui est public et ce qui ne l'est pas | Gouvernance | Ouverte | 26/11/2026 |
| DA-34 | Ce que recouvre la « 2.0 » | Catalogue | Ouverte | 26/11/2026 |
| DA-35 | Produits candidats de la première vague | Architecture | Ouverte | 26/11/2026 |
| DA-36 | Lien entre la brique Identité et l'e-ID | Identité | Ouverte | 26/11/2026 |
| DA-37 | Exploitant de l'annuaire national hébergé | Identité | Ouverte | 26/11/2026 |

## Décisions arrêtées

### DA-01. FHIR, format d'échange des données de santé

| État et date | Arrêtée le 26/11/2026 |
|---|---|
| Domaine | Santé |
| Auteur | Arbitrage du 26 novembre 2026, inscrit au catalogue des livrables |
| Instance compétente | Le régulateur, avec le ministère chargé de la Santé, chef de file du secteur |
| Contexte | L'extension santé vise à permettre aux formations sanitaires, publiques et privées, de partager les informations du patient. Plusieurs logiciels de dossier médical sont déjà en usage au Togo et n'échangent pas dans un format commun. |
| Options | 1. Un seul format imposé à tous les logiciels : FHIR (Fast Healthcare Interoperability Resources), standard international d'échange des données de santé. Effet : chaque logiciel s'adapte une fois, et la certification se fait sur une seule suite de tests. <br> 2. Laisser coexister les formats des logiciels en place et convertir les échanges au point d'accès. Effet : aucun logiciel n'est modifié, mais chaque format ajoute un convertisseur à maintenir. |
| Choix | Un seul format : FHIR est le standard d'échange imposé à toute l'extension santé. |
| Motifs et conséquences | Un format unique ouvre la certification des logiciels hospitaliers sur une même suite de tests. La version de FHIR et les profils à imposer restent à fixer (DA-31). |
| Références | Catalogue des livrables, extension santé ; J2 ; DA-21, DA-31 |

### DA-02. Accès des acteurs extérieurs à l'administration

| État et date | Arrêtée le 26/11/2026 |
|---|---|
| Domaine | Sécurité et interopérabilité |
| Auteur | Arbitrage du 26 novembre 2026, inscrit au catalogue des livrables |
| Instance compétente | Le régulateur, avec l'Agence nationale de la cybersécurité (ANCy) |
| Contexte | Des acteurs privés, comme les formations sanitaires privées ou les éditeurs de logiciels, ont besoin d'échanger avec les briques de l'État. Un accès ouvert sur internet multiplierait les points d'entrée à protéger. |
| Options | 1. Un accès par internet, protégé par le chiffrement et par des jetons d'accès. Effet : chaque brique devient un point d'entrée exposé à internet, à protéger séparément. <br> 2. Un point d'accès des tiers unique, sur un réseau dédié en VPN ou en SD-WAN, avec une authentification TLS du serveur et du client. Effet : un seul point d'entrée à surveiller, au prix d'un raccordement réseau pour chaque organisation tierce. |
| Choix | Le point d'accès des tiers, sur réseau dédié en VPN ou SD-WAN, avec TLS mutuel. Un acteur extérieur n'y accède qu'après habilitation. |
| Motifs et conséquences | Les exigences ARC-04, ARC-11 et SEC-04 en découlent. L'autorité qui délivre et révoque les certificats des tiers reste à désigner (DA-23). |
| Références | Cadre de spécification, ARC-04, ARC-11, SEC-04 ; brique Habilitation des tiers ; DA-23 |

### DA-03. L'ATD, régulateur de la TOGOSTACK

| État et date | Arrêtée le 14/12/2026 |
|---|---|
| Domaine | Gouvernance |
| Auteur | Gouvernance digitale de l'ATD |
| Instance compétente | Le directeur général de l'ATD ; le décret (H1) donnera sa base juridique à la désignation |
| Contexte | La TOGOSTACK sera rendue opposable par décret. Il lui faut une autorité qui publie les versions, rend les avis conformes, accorde les dérogations et certifie. La première rédaction du cadre de spécification parlait du « régulateur » sans le désigner. |
| Options | 1. L'ATD, qui pilote déjà l'architecture de référence et porte la TOGOSTACK dans son programme 2027. Effet : la régulation démarre sans nouvelle institution, mais l'ATD juge aussi ses propres projets, d'où la séparation des fonctions (DA-09). <br> 2. Le ministère chargé du numérique, directement. Effet : une autorité politique tranche des questions techniques, sans équipe dédiée. <br> 3. Une autorité distincte, créée par le décret. Effet : une indépendance complète, mais une création qui repousse la régulation au-delà de 2027. |
| Choix | L'ATD est le régulateur de la TOGOSTACK ; elle exerce ce rôle par sa Gouvernance digitale. |
| Motifs et conséquences | L'ATD conduit aussi des projets : la charte sépare donc en son sein la conformité, l'architecture et le produit (DA-09). Le projet de décret (H1) reprend cette désignation. |
| Références | Charte de gouvernance (A2), § 2.1 ; programme 2027 de l'ATD, axe 1 ; DA-09 |

### DA-04. Présidence du comité d'architecture

| État et date | Arrêtée le 14/12/2026 |
|---|---|
| Domaine | Gouvernance |
| Auteur | Gouvernance digitale de l'ATD |
| Instance compétente | Le directeur général de l'ATD, par l'adoption de la charte |
| Contexte | Le comité d'architecture valide les spécifications, désigne les implémentations de référence et arrête les avis sur les projets de l'ATD. Son président fixe l'ordre du jour et départage les voix. |
| Options | 1. Le responsable de la Gouvernance digitale de l'ATD. Effet : le comité est présidé par celui qui pilote l'architecture de référence et en connaît les dossiers. <br> 2. Le directeur général de l'ATD. Effet : un poids institutionnel fort, mais le directeur général présiderait le comité dont il signe ensuite les actes. <br> 3. Un membre extérieur à l'ATD, élu par le comité. Effet : une indépendance visible, au prix d'une présidence éloignée du secrétariat qui prépare les séances. |
| Choix | Le comité est présidé par le responsable de la Gouvernance digitale de l'ATD. |
| Motifs et conséquences | Le président a voix prépondérante en cas d'égalité. Pour un avis ou une dérogation sur un projet de l'ATD, les membres de l'ATD ne votent pas et le doyen des membres extérieurs préside. |
| Références | Charte de gouvernance (A2), § 2.3 ; GOV-16 ; DA-08 |

### DA-05. Maintien d'une version majeure dépréciée

| État et date | Arrêtée le 14/12/2026 |
|---|---|
| Domaine | Processus |
| Auteur | Gouvernance digitale de l'ATD |
| Instance compétente | Le régulateur, sur proposition du comité d'architecture |
| Contexte | L'exigence ARC-05 impose de servir la version majeure précédente d'une interface de programmation (API) pendant un délai fixé après la publication de la suivante ; la première rédaction des exigences transversales (B5) laissait ce délai en blanc. Les systèmes en production ont besoin de temps pour migrer, sans bloquer l'évolution des briques. |
| Options | 1. Un délai court, de six mois. Effet : la charge des exploitants des briques est allégée, mais les systèmes en production ont peu de temps pour migrer. <br> 2. Un délai de douze mois. Effet : un an de coexistence de deux versions majeures, qui laisse le temps de migrer sans figer l'évolution des briques. <br> 3. Un délai long, de vingt-quatre mois. Effet : les systèmes en place sont mieux protégés, mais chaque brique sert deux versions pendant deux ans. |
| Choix | Une version majeure dépréciée reste valable et servie au moins douze mois après la publication de celle qui la remplace. L'acte de publication peut fixer une date de fin plus lointaine, jamais plus proche, sauf retrait pour défaut grave. |
| Motifs et conséquences | Douze mois devient la valeur de ARC-05. Le processus de spécification en tire les règles PRO-17 et PRO-19. |
| Références | Cadre de spécification, ARC-05 ; processus de spécification (A3), § 5.1, PRO-17, PRO-19 |

### DA-06. Délais d'examen des propositions et des correctifs

| État et date | Arrêtée le 14/12/2026 |
|---|---|
| Domaine | Processus |
| Auteur | Gouvernance digitale de l'ATD |
| Instance compétente | Le comité d'architecture, par la validation du processus de spécification |
| Contexte | Une proposition de spécification ne peut pas attendre indéfiniment l'examen du comité, et un correctif sans effet visible n'a pas à suivre le même parcours qu'une évolution. |
| Options | 1. Laisser le comité fixer les délais au cas par cas. Effet : de la souplesse, mais aucun contributeur ne sait quand sa proposition sera examinée. <br> 2. Fixer des règles communes à toutes les spécifications. Effet : des délais connus d'avance, inscrits au processus de spécification (A3). |
| Choix | Des règles communes : une proposition complète est examinée au plus tard à la deuxième séance du comité qui suit son dépôt ; une version corrective passe par la seule revue de forme et est publiée avec l'acte suivant. Les commentaires sont recueillis par les revues du processus de spécification. |
| Motifs et conséquences | La règle PRO-05 en découle. Le parcours des autres versions, et la revue des commentaires, relèvent du processus de spécification (A3). |
| Références | Processus de spécification (A3), § 2.4 et § 3, PRO-05 |

### DA-07. Présentation de la TOGOSTACK séparée de la doctrine

| État et date | Arrêtée le 14/12/2026 |
|---|---|
| Domaine | Catalogue |
| Auteur | Gouvernance digitale de l'ATD |
| Instance compétente | Le comité d'architecture, qui valide les livrables de la famille A |
| Contexte | Le catalogue prévoyait un seul livrable A1, « Vision ». Le texte devait à la fois porter la doctrine du gouvernement natif IA et décrire la TOGOSTACK elle-même, qui n'ont ni le même objet ni les mêmes lecteurs. |
| Options | 1. Un seul document qui traite des deux sujets. Effet : un texte unique, qui mêle la doctrine de l'État et la description d'un outil. <br> 2. Deux documents distincts. Effet : la doctrine (A1) reste stable, la présentation (A10) évolue avec la TOGOSTACK. |
| Choix | Deux documents : A1, Vision et doctrine du gouvernement natif IA (`togostack-vision`), et A10, Présentation de la TOGOSTACK (`togostack-presentation`), ajouté à la famille A. |
| Motifs et conséquences | La famille A compte un livrable de plus. A1 ne décrit plus l'outil ; A10 renvoie à A1 pour la doctrine. |
| Références | Catalogue des livrables, famille A ; A1 ; A10 |

### DA-38. L'agriculture, deuxième extension sectorielle

| État et date | Arrêtée le 15/12/2026 |
|---|---|
| Domaine | Agriculture |
| Auteur | Gouvernance digitale de l'ATD |
| Instance compétente | Le comité d'architecture, avec le ministère chargé de l'Agriculture, chef de file du secteur |
| Contexte | Après la santé (DA-21), le programme des secteurs (J3) fixe l'ordre des extensions suivantes. Le catalogue citait déjà l'agriculture comme deuxième secteur. |
| Options | 1. L'agriculture. Effet : le ministère chargé de l'agriculture devient chef de file de la deuxième extension, après la santé. <br> 2. Un autre secteur. Effet : l'ordre des extensions suivantes reste entièrement à fixer par le programme des secteurs (J3). |
| Choix | L'agriculture est la deuxième extension sectorielle de la TOGOSTACK, après la santé. |
| Motifs et conséquences | Le programme des secteurs (J3) l'inscrit en deuxième position ; le ministère chargé de l'Agriculture en est le chef de file et rédige l'extension avec un groupe de travail sectoriel, selon le gabarit d'extension (J1). Les systèmes d'information agricoles en usage sont à inventorier dans l'état des lieux (A8). |
| Références | Catalogue des livrables, J1, J3 ; charte (A2), § 3.3 ; DA-21 |

## Décisions proposées

Ces décisions sont retenues par un livrable en projet : le cadre de spécification, le catalogue, la charte, le processus ou une brique. Chacune devient arrêtée quand l'instance compétente valide le livrable qui la porte.

### DA-08. Composition et règles du comité d'architecture

| État et date | Proposée le 14/12/2026 |
|---|---|
| Domaine | Gouvernance |
| Auteur | Gouvernance digitale de l'ATD, dans la charte de gouvernance (A2) |
| Instance compétente | Le directeur général de l'ATD, par l'adoption de la charte |
| Contexte | Le cadre de spécification confie au comité d'architecture des décisions qui engageront tous les projets de l'État. Sa composition décide de sa crédibilité auprès des administrations qui n'en font pas partie. |
| Options | 1. Un comité interne à l'ATD. Effet : des décisions rapides, mais un référentiel jugé par la seule ATD. <br> 2. Un comité interinstitutionnel où les membres extérieurs à l'ATD et aux opérateurs sont majoritaires. Effet : des décisions partagées entre institutions, qui rendent le référentiel crédible hors de l'ATD. <br> 3. Un comité ouvert aussi aux éditeurs et aux intégrateurs. Effet : les éditeurs voteraient les règles qui fondent les marchés auxquels ils répondent. |
| Choix proposé | Un comité interinstitutionnel : le président et un autre représentant de la Gouvernance digitale, un représentant du Togo AI Lab, de la Société d'infrastructures numériques (SIN), de l'ANCy et de l'Agence nationale d'identification (ANID), trois directeurs des systèmes d'information (DSI) de ministères désignés pour un an par rotation. L'Instance de protection des données à caractère personnel (IPDCP) siège avec voix consultative ; les éditeurs, intégrateurs et prestataires ne siègent pas. Quorum : la moitié des membres délibératifs, dont deux extérieurs à l'ATD. Décision par consensus, à défaut à la majorité des présents. |
| Motifs et conséquences | Les règles GOV-04 et GOV-05 en découlent. L'IPDCP garde son indépendance pour contrôler plus tard les systèmes construits selon le référentiel. Les éditeurs s'expriment dans les groupes de travail et lors des consultations. |
| Références | Charte de gouvernance (A2), § 2.3, GOV-04 à GOV-07 ; DA-04 |

### DA-09. Séparation des fonctions au sein de l'ATD

| État et date | Proposée le 14/12/2026 |
|---|---|
| Domaine | Gouvernance |
| Auteur | Gouvernance digitale de l'ATD, dans la charte de gouvernance (A2) |
| Instance compétente | Le directeur général de l'ATD, par l'adoption de la charte |
| Contexte | L'ATD rend les avis conformes et conduit elle-même des projets numériques. Sans règle, elle jugerait sa propre conformité. |
| Options | 1. Une seule équipe qui écrit les règles et contrôle leur application. Effet : l'organisation la plus simple, mais l'ATD jugerait seule la conformité de ses propres projets. <br> 2. Le contrôle confié à une entité extérieure à l'ATD. Effet : une indépendance complète, mais une entité à créer ou à mandater. <br> 3. Trois fonctions séparées au sein de l'ATD, assorties de garde-fous. Effet : la régulation reste à l'ATD, avec une cellule de conformité qui ne conduit aucun projet. |
| Choix proposé | Trois fonctions séparées : la Conformité, confiée à une cellule de conformité de la Gouvernance digitale qui ne conduit aucun projet ; l'Architecture, exercée par le reste de la Gouvernance digitale ; le Produit, exercé par les équipes de projet. Les avis sur les projets de l'ATD sont arrêtés par le comité, sans vote des membres de l'ATD, et publiés avec leurs motifs. |
| Motifs et conséquences | Les règles GOV-03 et GOV-14 à GOV-19 en découlent, dont le rapport annuel de la régulation et la revue externe de la charte. |
| Références | Charte de gouvernance (A2), § 2.2 et § 4 ; DA-03 |

### DA-10. Recours contre les décisions du régulateur

| État et date | Proposée le 14/12/2026 |
|---|---|
| Domaine | Gouvernance |
| Auteur | Gouvernance digitale de l'ATD, dans la charte de gouvernance (A2) |
| Instance compétente | Le directeur général de l'ATD, par l'adoption de la charte ; le ministre chargé du numérique pour le second recours |
| Contexte | Un avis défavorable, un refus de dérogation ou un retrait de certification touche une administration ou un éditeur. Lorsque la décision porte sur un projet de l'ATD, un recours tranché par l'ATD la laisserait juge et partie. |
| Options | 1. Tous les recours portés devant le directeur général de l'ATD. Effet : une procédure simple, mais l'ATD tranche seule les recours sur ses propres projets. <br> 2. Un second recours porté hors de l'ATD lorsque la décision concerne l'un de ses projets. Effet : un recours tranché hors de la partie en cause, par le ministre chargé du numérique. |
| Choix proposé | Un premier recours devant le régulateur, par réexamen ; un second recours devant le directeur général de l'ATD, ou devant le ministre chargé du numérique quand le projet ou le logiciel est porté par l'ATD ou par un opérateur. |
| Motifs et conséquences | La règle GOV-22 en découle. Les délais et les pièces de chaque recours relèvent de la procédure d'avis conforme (F6). Les voies de recours de droit commun restent ouvertes. |
| Références | Charte de gouvernance (A2), § 5.2, GOV-22 ; F6 |

### DA-11. Six états du cycle de vie et instance de chacun

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Processus |
| Auteur | Cadre de spécification (§ 1.3), repris par la charte (A2) et le processus (A3) |
| Instance compétente | Le comité d'architecture, par la validation du cadre de spécification |
| Contexte | GovStack ne définit pas d'états pour ses spécifications. Une spécification de la TOGOSTACK deviendra une obligation : chacun a besoin de savoir si une version est opposable, et qui l'a décidé. |
| Options | 1. Ne suivre que les numéros de version, comme GovStack. Effet : rien ne dit si une version est opposable ni qui l'a décidé. <br> 2. Définir des états, chacun décidé par une instance désignée. Effet : chaque version a un état connu, et seul l'état Publiée la rend opposable. |
| Choix proposé | Six états : Proposition, Projet, Candidate, Publiée, Dépréciée, Retirée ; seule une version Publiée est opposable. Le comité déclare un texte Candidate après un test sur la GovTech Sandbox ou sur un pilote ; le régulateur publie, déprécie et retire. Une proposition refusée ou un projet abandonné est classé sans suite. |
| Motifs et conséquences | Les règles GOV-09, GOV-10 et PRO-04 à PRO-08 en découlent. Chaque passage d'état est inscrit au journal du registre. |
| Références | Cadre de spécification, § 1.3 ; charte (A2), § 3.1 ; processus (A3), § 2 |

### DA-12. Forme des identifiants et numérotation des versions

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Processus |
| Auteur | Cadre de spécification (§ 1.1 et § 1.3), complété par le processus (A3) |
| Instance compétente | Le comité d'architecture, par la validation du cadre de spécification |
| Contexte | Une spécification sera citée dans des marchés, des avis conformes et d'autres spécifications : son identifiant a besoin d'être stable, et sa version de dire à chaque utilisateur s'il a quelque chose à faire. |
| Options | 1. Transposer les formes de GovStack (govstack-bb-[nom], govstack-cfr-[thème]) et sa numérotation à trois chiffres. Effet : la correspondance avec GovStack se lit directement. <br> 2. Créer une nomenclature propre à la TOGOSTACK. Effet : une forme libre, au prix d'une table de correspondance à tenir. |
| Choix proposé | Les formes de GovStack transposées : togostack-[type]-[nom], en minuscules, sans accent, avec des tirets, jamais réutilisé ; une exigence se cite par l'identifiant, un croisillon et sa référence (`togostack-cfr#SEC-03`). Versions à trois chiffres, majeur, mineur, correctif ; les versions de travail portent un numéro 0.x.y ou un suffixe -projet.n ou -candidate.n. |
| Motifs et conséquences | Les types « extension » et « cas d'usage » s'ajoutent à ceux de GovStack. Les règles PRO-12, PRO-13 et PRO-26 en découlent. |
| Références | Cadre de spécification, § 1.1 et § 1.3 ; processus (A3), § 4 |

### DA-13. Exigences de sécurité et d'IA intangibles par défaut

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Architecture |
| Auteur | Cadre de spécification (§ 1.2) |
| Instance compétente | Le comité d'architecture, par la validation du cadre de spécification |
| Contexte | Une brique ou une extension sectorielle hérite des exigences transversales et peut les modifier selon leur portée : intangible, extensible ou remplaçable. Il faut fixer la portée par défaut. |
| Options | 1. Toutes les exigences extensibles par défaut. Effet : une brique ou une extension peut adapter toute exigence, y compris en sécurité et en IA. <br> 2. Les exigences DOIT et NE DOIT PAS de sécurité et d'IA intangibles, les autres extensibles. Effet : la sécurité et le contrat natif IA restent identiques partout ; le reste s'adapte. <br> 3. Toutes les exigences intangibles. Effet : aucune adaptation possible, même pour un secteur qui a besoin de règles plus strictes. |
| Choix proposé | Les exigences DOIT et NE DOIT PAS des thèmes Sécurité et IA sont intangibles par défaut ; les autres sont extensibles. Une exigence n'est remplaçable que si elle le dit. |
| Motifs et conséquences | Aucune brique ni aucune extension sectorielle ne peut affaiblir la sécurité ou le contrat natif IA ; elles peuvent seulement le durcir. |
| Références | Cadre de spécification, § 1.2 ; processus (A3), PRO-25 |

### DA-14. La règle décrit une fonction, le produit n'en est que l'implémentation

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Architecture |
| Auteur | Cadre de spécification (§ 1.4) et catalogue des livrables |
| Instance compétente | Le comité d'architecture, par la validation du cadre de spécification |
| Contexte | Une spécification qui nomme un produit enferme l'État chez un éditeur et rend la règle suspecte d'avoir été écrite pour lui. |
| Options | 1. Spécifier les produits retenus. Effet : l'État dépend de l'éditeur choisi, et la règle paraît écrite pour lui. <br> 2. Spécifier des fonctions et des interfaces, et ne citer le produit que dans une section informative. Effet : le produit se remplace sans modifier les exigences. |
| Choix proposé | Les sections 1 à 11 d'une spécification de brique ne nomment aucun produit. Le produit n'apparaît qu'à la section 12, « Implémentation de référence », qui est informative et ne crée aucune exigence. Le produit peut être remplacé sans modifier les briques voisines. |
| Motifs et conséquences | L'exigence ARC-06 en découle, ainsi que la désignation de l'implémentation de référence par le comité, sur mesures publiées (GOV-12). |
| Références | Cadre de spécification, § 1.4, ARC-06 ; charte (A2), § 4.3, GOV-12 ; DA-22, DA-35 |

### DA-15. Reprise des spécifications de GovStack

| État et date | Proposée le 14/12/2026 |
|---|---|
| Domaine | Architecture |
| Auteur | Gouvernance digitale de l'ATD, dans le processus de spécification (A3) |
| Instance compétente | Le comité d'architecture, brique par brique, en acceptant la proposition |
| Contexte | Huit briques de la TOGOSTACK ont un équivalent dans GovStack. Pour chacune, il faut choisir entre adopter la spécification de GovStack avec un complément togolais, ou la réécrire. |
| Options | 1. Adopter partout la spécification de GovStack, avec un complément togolais. Effet : une reprise rapide, mais des textes parfois éloignés des systèmes togolais. <br> 2. Réécrire partout. Effet : des textes adaptés, au prix d'un travail long et d'un écart avec GovStack. <br> 3. Choisir brique par brique, selon des règles communes. Effet : le choix suit chaque brique, avec des règles de reprise communes (PRO-24). |
| Choix proposé | Le choix se fait brique par brique : la proposition dit si elle adopte ou réécrit, et le comité tranche en l'acceptant. La version de GovStack reprise est figée ; le complément ne contient que ce qui diffère ; le texte opposable est le texte français publié par la TOGOSTACK. |
| Motifs et conséquences | La règle PRO-24 en découle. Pour le Médiateur d'échange, le choix entre adoption avec complément et spécification dérivée reste à faire à ce titre. |
| Références | Processus de spécification (A3), § 6.3, PRO-24 ; brique Médiateur d'échange, § 10.4 |

### DA-16. Source unique des textes dans le dépôt de référence

| État et date | Proposée le 14/12/2026 |
|---|---|
| Domaine | Outillage |
| Auteur | Catalogue des livrables, repris par le processus de spécification (A3) |
| Instance compétente | Le comité d'architecture |
| Contexte | Le catalogue envisageait de publier le portail documentaire avec un service hébergé par un éditeur. Le principe 8 du cadre de référence demande que l'État puisse changer d'outil sans perdre ses contenus. |
| Options | 1. Rédiger directement dans l'outil de publication hébergé. Effet : une mise en place rapide, mais des textes qui restent chez l'éditeur de l'outil. <br> 2. Tenir les textes en Markdown dans le dépôt de référence (G1) et produire le portail à partir du dépôt. Effet : l'outil de publication se remplace sans perte de texte. |
| Choix proposé | Le texte de référence de toute spécification est celui du dépôt de référence, en Markdown ; chaque version y est marquée par une étiquette, et le portail est produit à partir de l'étiquette de la version publiée. |
| Motifs et conséquences | Les règles PRO-01, PRO-28 et PRO-29 en découlent. L'outil qui produit le portail n'est pas encore choisi ; il est remplaçable. |
| Références | Catalogue des livrables, décisions préalables ; processus (A3), § 8 ; G1 |

### DA-17. Porteurs des familles de livrables

| État et date | Proposée le 14/12/2026 |
|---|---|
| Domaine | Gouvernance |
| Auteur | Gouvernance digitale de l'ATD, dans la charte de gouvernance (A2) |
| Instance compétente | Le directeur général de l'ATD, par l'adoption de la charte |
| Contexte | Le catalogue compte dix familles de livrables. Pour chacune, il faut désigner l'entité qui rédige et l'instance qui valide. |
| Options | 1. Un porteur unique, la Gouvernance digitale, pour toutes les familles. Effet : un seul interlocuteur, mais toute la charge sur la Gouvernance digitale. <br> 2. Un porteur par famille, au plus près de ceux qui exploitent ou appliquent. Effet : chaque famille est rédigée par ceux qui la mettent en œuvre. |
| Choix proposé | Un porteur par famille. La Gouvernance digitale rédige les familles A et B ; un groupe de travail par brique la famille C ; les administrations pilotes la famille D ; les opérateurs la famille E ; la cellule de conformité la famille F ; le Togo AI Lab, la SIN et les équipes de réalisation la famille G ; les juristes de l'ATD la famille H ; le ministère chef de file la famille J. Le comité valide les familles A à D, G et J ; la Gouvernance digitale la famille E ; le régulateur la famille F ; le directeur général les familles H et I. |
| Motifs et conséquences | La publication de ce qui devient opposable reste au régulateur, quelle que soit la famille. |
| Références | Charte de gouvernance (A2), § 3.3 |

### DA-18. Application aux systèmes déjà en production

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Conformité |
| Auteur | Cadre de spécification (§ 1.2), repris par la doctrine (A1) |
| Instance compétente | Le régulateur, sur proposition du comité d'architecture |
| Contexte | L'e-ID, le guichet national des démarches administratives digitalisées (GNDAD), GouvCheck et le réseau sécurisé inter-administration (RSIA) sont déjà en production. Leur imposer toutes les exigences dès la publication les mettrait hors règle ; les en dispenser viderait le référentiel de sa portée. |
| Options | 1. Toutes les exigences opposables dès la publication. Effet : les systèmes en production seraient hors règle dès la publication. <br> 2. Les systèmes existants dispensés. Effet : le référentiel ne s'appliquerait qu'aux systèmes nouveaux. <br> 3. Des vagues d'application et une trajectoire de mise en conformité par système. Effet : chaque système en production rejoint les exigences à une échéance connue. |
| Choix proposé | Un nouveau système respecte toutes les exigences DOIT et NE DOIT PAS dès sa mise en service. Pour un système en production, chaque exigence devient opposable selon sa vague : V0 dès la publication, V1 douze mois après, V2 vingt-quatre mois après. Par défaut, la sécurité et l'IA sont en V0, l'architecture, les données et la qualité en V1, le déploiement en V2. Chaque système suit une trajectoire fixée par la politique de mise en conformité de l'existant (F11), sans être remplacé d'office. |
| Motifs et conséquences | Les vagues se comptent à partir de la date d'effet de la version qui introduit l'exigence (PRO-20). Le décret (H1) suppose ce principe validé. |
| Références | Cadre de spécification, § 1.2 ; doctrine (A1), engagement 11 ; processus (A3), § 5.2 ; F11 |

### DA-19. Périmètre des briques

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Architecture |
| Auteur | Catalogue des livrables |
| Instance compétente | Le comité d'architecture |
| Contexte | GovStack définit quatorze briques. La TOGOSTACK couvre en outre l'IA et la connaissance, et part des systèmes en place. |
| Options | 1. Reprendre les quatorze briques de GovStack. Effet : une correspondance directe avec GovStack, mais ni l'IA, ni la connaissance, ni les systèmes en place ne sont couverts. <br> 2. Une liste propre à la TOGOSTACK, mise en correspondance avec celle de GovStack. Effet : un périmètre à la mesure des besoins togolais, avec une table de correspondance à tenir. |
| Choix proposé | Vingt et une briques : ajout des paiements, de la messagerie et du portefeuille ; planification rattachée au guichet ; fusion du lac de données et du décisionnel ; retrait du backend métier et de la place de marché. |
| Motifs et conséquences | Chaque brique GovStack est traitée : équivalente, ajoutée, rattachée ou écartée (DA-20). Le périmètre conditionne l'ordre de production et la constitution des groupes de travail. |
| Références | Catalogue des livrables, correspondance avec GovStack et décisions préalables ; DA-20 |

### DA-20. La brique E-Marketplace de GovStack est écartée

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Architecture |
| Auteur | Catalogue des livrables |
| Instance compétente | Le comité d'architecture |
| Contexte | GovStack définit une brique E-Marketplace, place de marché électronique. Le catalogue demande d'inscrire au registre le sort qui lui est fait. |
| Options | 1. Reprendre la brique. Effet : une brique de plus à spécifier, sans besoin identifié à ce jour. <br> 2. L'écarter du périmètre. Effet : un besoin futur passe par une proposition de spécification. |
| Choix proposé | La brique est écartée : aucune brique de la TOGOSTACK ne lui correspond. |
| Motifs et conséquences | Un besoin futur de place de marché passerait par une proposition de spécification, selon le processus ordinaire. |
| Références | Catalogue des livrables, correspondance avec GovStack ; DA-19 |

### DA-21. La santé, première extension sectorielle

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Santé |
| Auteur | Catalogue des livrables |
| Instance compétente | Le comité d'architecture, avec le ministère chargé de la Santé |
| Contexte | Les extensions sectorielles complètent le socle pour un secteur. Il faut choisir le premier, qui éprouvera le gabarit d'extension (J1). |
| Options | 1. La santé. Effet : l'extension s'appuie sur un format déjà arrêté (DA-01) et sur des logiciels de santé en usage. <br> 2. Un autre secteur ; l'agriculture est le deuxième cité par le catalogue. Effet : la santé attendrait, alors que son format d'échange est déjà arrêté. |
| Choix proposé | La santé est la première extension sectorielle (`togostack-ext-sante`), placée à l'étape 3 de l'ordre de production. |
| Motifs et conséquences | Pour que la santé démarre plus tôt, les briques Habilitation des tiers, Consentement et Registres et référentiels remonteraient à l'étape 1, avec H9 et F10. Les logiciels de santé en usage sont à inventorier dans l'état des lieux de l'existant (A8). |
| Références | Catalogue des livrables, extension santé et ordre de production ; J2, J3 ; DA-01, DA-38 |

### DA-22. Implémentations de référence des briques Identité et Médiateur

| État et date | Proposée le 26/11/2026 |
|---|---|
| Domaine | Architecture |
| Auteur | Catalogue des livrables ; briques Identité et délégation et Médiateur d'échange |
| Instance compétente | Le comité d'architecture, sur mesures publiées (GOV-12) |
| Contexte | Les briques Identité et Médiateur ouvrent la première vague. Des systèmes existent déjà pour ces fonctions. |
| Options | 1. Partir des systèmes en place, rattachés aux briques. Effet : la première vague démarre vite sur des systèmes connus, sans comparaison avec d'autres produits. <br> 2. Mettre des produits en concurrence sur banc d'essai avant tout choix. Effet : un choix mesuré, mais une première vague retardée le temps des bancs d'essai. |
| Choix proposé | Pour l'Identité et délégation : le fournisseur d'identité libre déjà déployé, l'annuaire existant des agents publics comme source, l'e-ID comme source de l'identité des citoyens. Pour le Médiateur d'échange : le RSIA. Les produits sont nommés à la section 12 de chaque brique et dans l'état des lieux de l'existant (A8). |
| Motifs et conséquences | Ces produits ne créent aucune exigence (DA-14). L'existence du RSIA ne vaut pas certification. La délégation à un agent IA repose sur une fonction du fournisseur d'identité encore en préversion, qui convient à un pilote mais pas encore à un service ouvert au public. |
| Références | Catalogue des livrables ; brique Identité, § 12 ; brique Médiateur, § 10 ; DA-14 |

## Décisions ouvertes

Ces décisions n'ont pas de choix. Chaque fiche donne les options connues, l'instance qui tranchera et ce qui en dépend. Une valeur laissée en blanc dans une exigence reste sans effet tant que sa fiche est ouverte.

### DA-23. Autorité qui délivre et révoque les certificats des tiers

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Sécurité |
| Auteur | Cadre de spécification (SEC-04) et catalogue des livrables |
| Instance compétente | Le régulateur, avec l'Agence nationale de la cybersécurité (ANCy) |
| Contexte | Le point d'accès des tiers repose sur une authentification TLS mutuelle (DA-02) : chaque organisation tierce reçoit un certificat révocable. |
| Options | 1. L'ANCy. Effet : l'autorité de sécurité délivre et révoque, au plus près de l'homologation. <br> 2. L'ATD, régulateur. Effet : la même autorité habilite les tiers et gère leurs certificats. <br> 3. Un prestataire de certification qualifié, désigné par le régulateur. Effet : un service spécialisé, sous le contrôle du régulateur, à contractualiser. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | L'exigence SEC-04 ; l'ouverture de l'extension santé aux acteurs privés ; la spécification de la brique Habilitation des tiers. |
| Références | Cadre de spécification, SEC-04 ; DA-02 |

### DA-24. Paramètres de chiffrement en transit

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Sécurité |
| Auteur | Cadre de spécification (SEC-05) |
| Instance compétente | L'ANCy |
| Contexte | Tout échange est chiffré en transit, avec les paramètres fixés par l'ANCy : versions du protocole, suites de chiffrement, longueur des clés. |
| Options | 1. TLS 1.3 seul. Effet : le niveau de sécurité le plus élevé, mais des systèmes existants à mettre à niveau avant tout raccordement. <br> 2. TLS 1.3, et TLS 1.2 avec des suites restreintes pour les systèmes existants, pendant une période fixée. Effet : les systèmes existants se raccordent tout de suite, avec une date de fin pour TLS 1.2. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Le test de SEC-05 dans la suite de conformité ; la configuration du point d'accès des tiers et du médiateur d'échange. |
| Références | Cadre de spécification, SEC-05 |

### DA-25. Durée de conservation des journaux

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Sécurité et données |
| Auteur | Cadre de spécification (SEC-14) |
| Instance compétente | Le régulateur, l'IPDCP consultée |
| Contexte | Chaque accès et chaque action sont journalisés (SEC-08) et le journal est conservé pendant une durée fixée pour chaque type d'événement. Une durée trop courte prive l'usager et le contrôleur de preuves ; une durée trop longue conserve des données personnelles sans nécessité. |
| Options | 1. Une durée unique pour tous les journaux. Effet : une règle facile à contrôler, mais trop longue pour certains journaux et trop courte pour d'autres. <br> 2. Une durée par type d'événement : accès, actions sur des données personnelles, actions d'agents IA, événements de sécurité. Effet : chaque journal est conservé le temps qu'exige son usage. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | L'exigence SEC-14 ; les valeurs chiffrées de la brique Identité (CFR-03 à CFR-06) ; le dimensionnement du stockage et de l'archivage. |
| Références | Cadre de spécification, SEC-08, SEC-13, SEC-14 |

### DA-26. Délais d'application des correctifs et des versions

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Sécurité et exploitation |
| Auteur | Cadre de spécification (SEC-10, QUA-10) |
| Instance compétente | L'ANCy pour les correctifs de sécurité ; les exploitants consultés |
| Contexte | Un correctif de sécurité est appliqué dans un délai fixé pour la classe de service de la brique, et les versions de la distribution dans un délai fixé. |
| Options | 1. Un délai unique pour toutes les briques. Effet : un délai facile à contrôler, mais identique pour une brique critique et pour une brique secondaire. <br> 2. Des délais par classe de service et par gravité de la faille. Effet : les briques critiques et les failles graves sont corrigées plus vite. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Les exigences SEC-10 et QUA-10 ; la définition des classes de service ; la version à support long de la distribution. |
| Références | Cadre de spécification, SEC-10, QUA-10 |

### DA-27. Intervalle des tests de restauration

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Exploitation |
| Auteur | Cadre de spécification (QUA-03) |
| Instance compétente | Le comité d'architecture, sur proposition des exploitants |
| Contexte | Les bases et les configurations sont sauvegardées hors site, et la restauration est testée à intervalle fixe. |
| Options | 1. Un intervalle unique, par exemple annuel ou semestriel. Effet : un calendrier commun, quelle que soit la criticité de la brique. <br> 2. Un intervalle par classe de service. Effet : les briques les plus critiques sont éprouvées plus souvent. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | L'exigence QUA-03 et son audit. |
| Références | Cadre de spécification, QUA-03 |

### DA-28. Format commun des traces

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Exploitation et IA |
| Auteur | Cadre de spécification (QUA-06, IA-05) |
| Instance compétente | Le comité d'architecture |
| Contexte | Chaque brique publie son état, ses mesures et ses traces au format commun, et chaque appel d'un agent IA laisse une trace : agent IA, usager, outil, données consultées. |
| Options | 1. OpenTelemetry, candidat retenu par le cadre. Effet : un format ouvert et déjà outillé, que les briques reprennent sans développement propre. <br> 2. Un format propre à la TOGOSTACK. Effet : un format sur mesure, mais à outiller et à maintenir. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Les exigences QUA-06 et IA-05 ; le banc d'essai des outils d'observabilité (G7) ; la brique Observabilité et sûreté de l'IA. |
| Références | Cadre de spécification, QUA-06, IA-05 ; DA-35 |

### DA-29. Grille nationale de classification des données

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Données |
| Auteur | Cadre de spécification (DAT-04) ; décision ouverte n° 8 du cadre de référence |
| Instance compétente | Le régulateur, l'ANCy et l'IPDCP consultées |
| Contexte | Toute donnée est classée selon une grille nationale. Le classement commande le chiffrement au repos, l'hébergement au Togo et le profil de déploiement. |
| Options | 1. Une grille à trois niveaux : public, interne, sensible. Effet : une grille facile à appliquer, sans niveau pour les informations les plus protégées. <br> 2. Une grille à quatre niveaux, avec un niveau réservé aux informations les plus protégées. Effet : ces informations relèvent d'un niveau distinct, servi par le profil Confidentiel. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Les exigences DAT-04, DAT-12 et SEC-06 ; le modèle commun de données et de connaissance (B10) ; le profil Confidentiel. |
| Références | Cadre de spécification, DAT-04 ; B10 |

### DA-30. Plafonds par défaut d'un agent IA

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | IA |
| Auteur | Cadre de spécification (AGT-04) |
| Instance compétente | Le comité d'architecture |
| Contexte | Un agent IA a des plafonds d'étapes, de sous-agents IA et de dépense par demande. Sans valeur par défaut, chaque concepteur fixerait les siens. |
| Options | 1. Des plafonds uniques pour tous les agents IA. Effet : une règle facile à contrôler, trop large pour les domaines à risque ou trop stricte pour les autres. <br> 2. Des plafonds par classe d'agent IA, selon le risque de son domaine. Effet : chaque agent IA reçoit des plafonds à la mesure de son risque. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | L'exigence AGT-04 ; le registre des agents IA et le concepteur d'agents IA. |
| Références | Cadre de spécification, AGT-04 |

### DA-31. Version de FHIR et profils imposés

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Santé |
| Auteur | Catalogue des livrables |
| Instance compétente | Le régulateur, avec le ministère chargé de la Santé |
| Contexte | FHIR est le format imposé (DA-01) ; il reste à fixer la version et les profils qui précisent son usage au Togo. |
| Options | 1. FHIR R4. Effet : la version la plus répandue dans les logiciels de santé du marché. <br> 2. FHIR R5. Effet : la version la plus récente, encore peu présente dans les logiciels en usage. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Le profil d'échange de l'extension santé ; la certification des logiciels hospitaliers. L'inventaire des logiciels en usage (A8) éclaire le choix. |
| Références | Catalogue des livrables, extension santé ; DA-01 ; A8 |

### DA-32. Architecture embarquée et profil Périphérie

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Déploiement |
| Auteur | Catalogue des livrables |
| Instance compétente | Le comité d'architecture |
| Contexte | L'architecture embarquée (B12) décrit comment la stack tient sur un équipement de terrain, sur un site isolé. Il faut dire comment elle s'articule avec les quatre profils de déploiement. |
| Options | 1. L'embarqué précise le profil Périphérie. Effet : quatre profils seulement ; l'embarqué est une variante du profil Périphérie. <br> 2. L'embarqué devient un cinquième profil. Effet : un profil de plus à décrire dans chaque brique. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Les profils de déploiement (B7) ; la section « Variantes par profil » de chaque brique ; la variante embarquée de la brique Identité. |
| Références | Catalogue des livrables, B7, B12 |

### DA-33. Ce qui est public et ce qui ne l'est pas

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Gouvernance |
| Auteur | Catalogue des livrables |
| Instance compétente | Le régulateur |
| Contexte | Les spécifications, les décisions et les commentaires sont publics par principe. Certains contenus peuvent exposer l'État : le profil Confidentiel, les résultats des tests de sûreté, le détail des failles. |
| Options | 1. Tout publier. Effet : une transparence complète, y compris pour des éléments de sécurité sensibles. <br> 2. Tout publier, sauf une liste fermée d'exceptions motivées. Effet : une transparence par défaut, avec des exceptions connues. <br> 3. Ne publier que les versions opposables. Effet : les travaux en cours restent invisibles aux contributeurs. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | La licence des spécifications (H6) ; l'ouverture aux contributions (A4) ; la publication du registre lui-même. |
| Références | Catalogue des livrables, décisions préalables ; processus (A3), PRO-23 ; H6 |

### DA-34. Ce que recouvre la « 2.0 »

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Catalogue |
| Auteur | Catalogue des livrables |
| Instance compétente | Le régulateur |
| Contexte | Le projet parle d'une TOGOSTACK 2.0. Si une version 1.0 existe, ses textes et ses choix sont à verser au projet. |
| Options | 1. Une TOGOSTACK 1.0 existe : elle est versée au registre et les décisions qu'elle contient y sont inscrites. Effet : un historique à reprendre au registre avant toute version nouvelle. <br> 2. « 2.0 » désigne une génération, et la numérotation des spécifications commence à 1.0.0. Effet : aucun historique à reprendre ; « 2.0 » ne sert qu'à nommer la démarche. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Le premier numéro de version publié ; la reprise éventuelle de textes antérieurs. |
| Références | Catalogue des livrables, décisions préalables |

### DA-35. Produits candidats de la première vague

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Architecture |
| Auteur | Catalogue des livrables ; décision ouverte n° 7 du cadre de référence |
| Instance compétente | Le comité d'architecture, sur mesures publiées (GOV-12) |
| Contexte | Pour la passerelle de modèles, les autorisations, l'index de la base de connaissance et l'observabilité, aucun produit n'est retenu. La charte demande que le choix repose sur des mesures publiées. |
| Options | 1. Désigner un produit par brique sur le seul examen documentaire. Effet : une désignation rapide, sans mesure de performance. <br> 2. Comparer les candidats sur banc d'essai (G7), puis désigner. Effet : une désignation sur mesures publiées (GOV-12), après les bancs d'essai. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Les implémentations de référence de la première vague ; la distribution (G2) ; les pilotes de mars 2027. |
| Références | Catalogue des livrables, G7 ; charte (A2), GOV-12 ; DA-14 |

### DA-36. Lien entre la brique Identité et l'e-ID

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Identité |
| Auteur | Cadre de référence ; brique Identité et délégation |
| Instance compétente | Le comité d'architecture, l'ANID décidant des conditions d'accès à l'e-ID |
| Contexte | L'e-ID est la source de l'identité des citoyens. Il faut convenir avec son opérateur du protocole par lequel il authentifie un citoyen pour la brique, et des attributs qu'il transmet. |
| Options | 1. Une fédération par OpenID Connect, protocole de la brique. Effet : l'e-ID se raccorde comme un fournisseur d'identité ordinaire, si l'ANID ouvre ce protocole. <br> 2. Un autre protocole offert par l'e-ID, avec une passerelle dans la brique. Effet : la brique porte une passerelle de plus à maintenir. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | Le passage de la brique Identité à l'état Candidate ; les niveaux de garantie ; l'accès des citoyens sans e-ID. |
| Références | Brique Identité, points ouverts ; charte (A2), § 2.1 |

### DA-37. Exploitant de l'annuaire national hébergé

| État et date | Ouverte le 26/11/2026 |
|---|---|
| Domaine | Identité |
| Auteur | Cadre de référence ; brique Identité et délégation |
| Instance compétente | Le régulateur, dans la convention entre opérateurs (H5) |
| Contexte | Les administrations qui n'ont pas d'annuaire de leurs agents publics utilisent un annuaire national hébergé (FR-03 de la brique Identité et délégation). Il faut en désigner l'exploitant. |
| Options | 1. L'ATD. Effet : l'annuaire est exploité par le régulateur, qui en contrôle aussi la conformité. <br> 2. La SIN. Effet : l'annuaire rejoint les infrastructures hébergées de la SIN. <br> 3. Le Togo AI Lab. Effet : l'annuaire est exploité avec les briques d'IA qui s'en servent. |
| Choix | Aucun à ce jour. |
| Ce qui en dépend | L'exigence FR-03 de la brique Identité ; la convention entre opérateurs (H5). |
| Références | Brique Identité, FR-03 et points ouverts ; H5 |
