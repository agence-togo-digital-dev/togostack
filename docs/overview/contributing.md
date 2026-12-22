# Guide de contribution

`togostack-contribuer` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Toute personne peut contribuer à la TOGOSTACK : commenter une spécification, signaler une erreur, demander une modification ou proposer une nouvelle spécification. Ce guide dit comment le faire, au bon format, pour que la contribution soit instruite sans aller-retour.

Une contribution recevable tient en trois règles : un seul changement par demande, la référence exacte de ce qu'elle modifie, et l'effet attendu sur la version. Le reste découle du cadre de spécification (B4), que ce guide applique sans le réécrire.

| Vous voulez… | Ce que vous faites | Où le trouver |
|---|---|---|
| Donner votre avis sur un texte | Déposer un commentaire sur l'exigence ou la section visée | Section 2.2 |
| Corriger une coquille ou un lien | Ouvrir une demande de modification de type correctif | Sections 2 et 3.1 |
| Changer une exigence, en ajouter ou en retirer une | Ouvrir une demande de modification complète | Sections 2 et 3.1 |
| Créer une brique, une extension sectorielle ou un cas d'usage | Déposer une proposition de spécification | Section 3.2 |
| Signaler une faille de sécurité | Écrire au secrétariat de la TOGOSTACK, sans rien publier | Section 2.4 |
| Rédiger une spécification de brique | Rejoindre le groupe de travail, puis suivre la liste de contrôle | Sections 1 et 7 |

## Objet et état

Ce document est le mode d'emploi de la contribution à la TOGOSTACK. Il traduit en gestes concrets le processus de spécification (A3) et fixe les conventions d'écriture que toute contribution respecte.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-contribuer` |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | Cadre de spécification (B4) pour les règles d'écriture ; charte de gouvernance (A2) pour les instances ; processus de spécification (A3) pour les états et les décisions |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Les règles propres à la contribution portent le préfixe CTB. Elles s'écrivent comme les exigences du cadre : un niveau (DOIT, NE DOIT PAS, DEVRAIT, PEUT), un énoncé qui reprend ce mot-clé en capitales, un mode de vérification et une origine.

## Qui peut contribuer

Commenter et proposer sont ouverts à tous ; rédiger un projet de spécification est réservé aux membres du groupe de travail ; décider revient aux instances fixées par la charte de gouvernance.

### Les cinq formes de contribution

| Contribution | Qui peut la faire | Ce qu'elle produit | Qui y donne suite |
|---|---|---|---|
| Commentaire | Toute personne : agent public, prestataire, éditeur, chercheur, citoyen | Un avis tracé et une réponse écrite publique | Le groupe de travail de la spécification |
| Signalement d'erreur | Toute personne | Une version corrective | Le rapporteur du groupe de travail |
| Demande de modification | Tout contributeur identifié | Une nouvelle version, mineure ou majeure | Le groupe de travail, puis l'instance qui décide de l'état visé |
| Proposition de spécification | Une administration, un opérateur, un groupe de travail | Une spécification à l'état « Proposition » | Le comité d'architecture, qui décide d'ouvrir un projet |
| Rédaction d'un projet | Les membres du groupe de travail | Les versions 0.x d'une spécification à l'état « Projet » | Le groupe de travail, sous la conduite du rapporteur |

### Devenir membre d'un groupe de travail

Le groupe de travail de chaque brique ou de chaque thème rédige ; la qualité de membre est accordée par son rapporteur, que désigne le comité d'architecture.

| Point | Règle |
|---|---|
| Qui peut en être | Les administrations, les opérateurs que sont l'Agence Togo Digital (ATD), le Togo AI Lab et la Société d'infrastructures numériques (SIN), les éditeurs, les intégrateurs et les prestataires. Un éditeur ou un intégrateur peut être membre d'un groupe de travail ; il ne siège pas au comité d'architecture. |
| Comment | La demande est adressée au secrétariat de la TOGOSTACK, tenu par la Gouvernance digitale de l'ATD, qui la transmet au rapporteur. |
| Ce qu'on s'engage à faire | Déclarer ses intérêts avant de siéger et les tenir à jour ; se retirer de toute délibération sur un produit, un projet ou un marché où l'on a un intérêt ; respecter les conventions de ce guide. |

### Règles de contribution

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| CTB-01 | DOIT | Toute contribution, hors commentaire, DOIT indiquer l'organisation du contributeur et son rôle ; une demande anonyme n'est pas instruite. | Revue | Nouveau |
| CTB-02 | DOIT | Un contributeur qui travaille pour un éditeur, un intégrateur ou un prestataire DOIT le déclarer dans sa contribution. | Revue | Charte, GOV-06 |
| CTB-03 | DOIT | Toute contribution DOIT respecter les règles de conduite de la TOGOSTACK : courtoisie, argument sur le fond, aucune publicité pour un produit. | Revue | GovStack |

## Le parcours d'une contribution

Une demande suit sept étapes, du dépôt à la publication ; à chacune, le contributeur sait où elle en est et qui en répond.

### Les sept étapes d'une demande de modification

| N° | Étape | Ce qui se passe | Qui agit |
|---|---|---|---|
| 1 | Vérifier | Le contributeur cherche si une demande semblable existe déjà ; s'il en trouve une, il la commente au lieu d'en ouvrir une nouvelle | Contributeur |
| 2 | Déposer | Il remplit le modèle de la section 3 et le dépose dans le dépôt de référence (G1) | Contributeur |
| 3 | Enregistrer | La demande reçoit une référence, passe la revue de forme et est confiée au groupe de travail compétent. Une demande incomplète est renvoyée avec la liste de ce qui manque | Secrétariat de la TOGOSTACK |
| 4 | Instruire | Le groupe de travail discute la demande avec son auteur, rédige le texte modifié et vérifie l'effet sur la version et sur les tests | Groupe de travail, rapporteur |
| 5 | Relire | Le texte modifié passe les revues prévues par le processus de spécification (A3) : revue de forme, revue par les pairs, revue de testabilité par la cellule de conformité, avis de l'Agence nationale de la cybersécurité (ANCy), de l'Agence nationale d'identification (ANID) ou de l'Instance de protection des données à caractère personnel (IPDCP) s'il touche à leur domaine. Un correctif ne passe que la revue de forme | Selon le processus de spécification (A3) |
| 6 | Décider | La demande est acceptée, acceptée en partie, refusée, reportée ou déclarée hors champ, par l'instance qui décide de l'état visé : groupe de travail pour un projet, comité d'architecture pour une candidate, régulateur pour une version publiée | Selon la charte de gouvernance (A2) |
| 7 | Intégrer | Le changement entre dans une nouvelle version : historique, notes de version (A6) et, s'il s'agit d'un choix d'architecture, registre des décisions (A7) | Groupe de travail, secrétariat |

Les délais de chaque étape sont ceux du processus de spécification (A3).

### Commenter

Un commentaire vise un endroit précis du texte et dit ce qui ne va pas ; il n'a pas besoin du modèle complet.

- Il cite la spécification, sa version et la référence de l'exigence ou le numéro de la section : `togostack-bb-identite-0`.1.0#FR-16.

- Il dit le problème en une ou deux phrases et, si possible, propose une rédaction.

- Il est déposé dans le dépôt de référence, ou adressé par écrit au secrétariat ; les deux voies ont la même valeur.

- Il est inscrit au registre des commentaires de la version, avec la réponse écrite et publique du groupe de travail et la suite donnée : accepté, accepté en partie, refusé, reporté ou hors champ.

- Si le commentaire appelle un changement, le groupe de travail ou son auteur le transforme en demande de modification.

### Où déposer

Le dépôt de référence (G1) est le seul lieu de dépôt : chaque spécification y est tenue en Markdown, et chaque demande y est suivie jusqu'à sa décision.

| Cas | Règle |
|---|---|
| Dans le dépôt | Une demande s'ouvre en remplissant le modèle de la section 3. Le texte modifié est proposé dans une demande de fusion qui cite la référence de la demande dans son titre, par exemple « DM-bb-identite-0007 : FR-18 devient obligatoire ». |
| Avant l'ouverture du dépôt | Le modèle est rempli dans un fichier Word et adressé à la Gouvernance digitale de l'ATD, qui tient le secrétariat de la TOGOSTACK ; elle l'enregistre et le verse au dépôt dès son ouverture, avec son historique. |
| Langue | Le français. Une citation de GovStack peut rester en anglais si elle est accompagnée de sa traduction. |

### Cas particuliers

| Cas | Ce qui change |
|---|---|
| Faille de sécurité | Rien n'est publié. Le signalement est adressé au secrétariat de la TOGOSTACK, qui saisit l'ANCy. Le correctif de sécurité urgent est testé sur la GovTech Sandbox, publié, puis confirmé par le comité d'architecture à sa séance suivante ; le détail de la faille n'est publié qu'après la correction des systèmes touchés |
| Extension sectorielle | Elle est proposée par le ministère du secteur ou avec lui ; le groupe de travail associe ses équipes et l'autorité du secteur |
| Reprise d'une spécification GovStack | La demande cite la page GovStack et sa version, puis ne décrit que le complément togolais : ce qui est ajouté, durci ou déclaré SANS OBJET |
| Contribution d'un éditeur sur sa propre brique | Elle est recevable, mais l'éditeur le déclare ; la décision est prise sans lui |
| Document classé ou profil Confidentiel | La partie non publique est déposée auprès du secrétariat, hors du dépôt public |

### Règles du parcours

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| CTB-04 | DOIT | Une demande de modification DOIT porter sur un seul changement ; deux changements indépendants font deux demandes. | Revue | GovStack |
| CTB-05 | DOIT | Une demande de fusion DOIT citer dans son titre la référence de la demande qu'elle met en œuvre. | Revue | GovStack |
| CTB-06 | DOIT | Toute demande DOIT recevoir une décision écrite et motivée, y compris en cas de refus ou de report. | Revue | GovStack |
| CTB-07 | NE DOIT PAS | Une faille de sécurité NE DOIT PAS être signalée dans un espace public ; elle est adressée au secrétariat de la TOGOSTACK. | Audit | Nouveau |
| CTB-08 | NE DOIT PAS | Une contribution NE DOIT PAS contenir de données personnelles réelles, de secret ni d'information classée ; les exemples utilisent des données fictives. | Revue | Nouveau |

## Modèles prêts à copier

Trois modèles couvrent toutes les contributions : la demande de modification, la proposition de spécification et le commentaire. Ils se copient tels quels ; une rubrique qui ne s'applique pas porte la mention « Néant » plutôt que d'être supprimée.

### Demande de modification

| Rubrique | Ce qu'on y écrit |
|---|---|
| Référence | Attribuée par le secrétariat à l'enregistrement : DM-[nom de la spécification]-[numéro d'ordre] |
| Titre | Le changement en une ligne, commençant par la référence visée : « FR-18 devient obligatoire » |
| Demandeur | Organisation, rôle, moyen de contact ; intérêts à déclarer |
| Spécification visée | Identifiant et version exacts : `togostack-bb-identite` 0.1.0 |
| Éléments touchés | Références complètes des exigences, sections ou interfaces concernées |
| Type de changement | Correctif, ajout, modification, retrait, dérogation de portée (extension ou remplacement d'une exigence transversale) |
| Motif | Le problème constaté, sur quel système ou quel projet, et la preuve : incident, résultat de test, texte de loi, retour d'usagers |
| Texte proposé | La rédaction actuelle et la rédaction proposée, côte à côte |
| Effet sur la version | Correctif, mineur ou majeur, avec la raison au regard du cadre de spécification (§ 1.3) ; pour un effet majeur, la note de migration |
| Effet sur la conformité | Tests à créer, modifier ou retirer ; preuve attendue pour toute nouvelle exigence DOIT ou NE DOIT PAS |
| Effet sur l'existant | Systèmes en production touchés, d'après l'état des lieux (A8) ; vague d'application proposée |
| Liens | Autres demandes, décisions du registre A7, page GovStack correspondante |
| Licence | « J'accepte que cette contribution soit publiée sous la licence de la TOGOSTACK et je certifie avoir le droit de la céder » |

### Proposition de spécification

Une proposition demande au comité d'architecture d'ouvrir un projet ; elle décrit un besoin, pas encore une solution. Le comité l'accepte, en fixant le mandat du groupe de travail et en désignant son rapporteur, ou la classe sans suite par une décision motivée.

| Rubrique | Ce qu'on y écrit |
|---|---|
| Identifiant proposé | Selon le cadre § 1.1 : `togostack-bb-[nom]`, `togostack-ext-[secteur]` ou `togostack-uc-[nom]` |
| Porteur | Administration ou opérateur qui la propose, et rapporteur pressenti |
| Besoin | Le problème que la spécification résout, pour quels usagers et quelles administrations |
| Recouvrement | Briques existantes qui couvrent déjà une partie du besoin, et pourquoi elles ne suffisent pas |
| Équivalent GovStack | Spécification GovStack correspondante, ou « Aucun » |
| Dépendances | Briques dont la nouvelle spécification aurait besoin |
| Existant | Systèmes en production qui remplissent déjà la fonction, d'après l'état des lieux de l'existant (A8) |
| Premier usage | Le projet ou le pilote sur lequel la spécification sera éprouvée |
| Composition du groupe | Administrations, opérateurs et prestataires à associer |

### Commentaire

| Rubrique | Ce qu'on y écrit |
|---|---|
| Endroit visé | togostack-[nom]-[version]#[référence] ou numéro de section |
| Constat | Ce qui pose problème, en une ou deux phrases |
| Proposition | Rédaction suggérée, facultative |
| Auteur | Nom de l'organisation ou « particulier » |

## Conventions de rédaction

Les conventions sont celles du cadre de spécification ; ce tableau les rassemble pour le contributeur et renvoie à leur source, qui fait foi.

### Identifiants et références

| Règle | Exemple | Source |
|---|---|---|
| Identifiant en minuscules, sans accent, avec des tirets | `togostack-bb-identite` | Cadre § 1.1 |
| Un nom désigne une fonction, jamais un produit | `togostack-bb-identite`, et non `togostack-bb-keycloak` | Cadre § 1.1 |
| Un chiffre précédé d'un tiret est réservé à la version | `togostack-bb-identite-1`.2.0 | Cadre § 1.1 |
| Une exigence se cite par l'identifiant, un croisillon et sa référence | `togostack-cfr#SEC-03` | Cadre § 1.1 |
| Référence d'exigence : un thème de trois lettres et un numéro ; FR pour les exigences fonctionnelles d'une brique, CFR pour ses exigences transversales propres | SEC-03, FR-16 | Cadre § 1.2 |
| Un numéro retiré n'est jamais réattribué | FR-12 retiré reste vacant | Cadre § 1.2 |

### Écrire une exigence

Une exigence énonce une seule obligation, en une phrase, et dit comment on la vérifie ; une exigence qu'on ne sait pas vérifier n'est pas publiée (cadre § 1.2).

| Élément | Règle |
|---|---|
| Niveau | DOIT (obligation opposable), NE DOIT PAS (interdiction opposable), DEVRAIT (recommandation, écart justifié), NE DEVRAIT PAS (pratique déconseillée, écart justifié), PEUT (option). SANS OBJET sert seulement de statut d'application, par décision écrite |
| Énoncé | Le sujet est la brique, l'agent IA ou le système ; le mot-clé est écrit en capitales dans l'énoncé comme dans la colonne Niveau ; une seule obligation ; aucun « et » qui en cache une deuxième ; une interdiction s'écrit avec NE DOIT PAS |
| Fonction clé | Pour une brique, la fonction de la section 4 à laquelle l'exigence se rattache |
| Vérification | Test, Revue ou Audit ; toute exigence DOIT ou NE DOIT PAS d'une brique a au moins un test ou une preuve |
| Origine | GovStack (avec le lien), cadre de spécification, ou « Nouveau » pour une proposition |
| Portée | Une brique hérite de toutes les exigences transversales ; elle peut durcir une exigence extensible, remplacer une exigence remplaçable en la citant, jamais toucher une exigence intangible |

### Produits, doublons et valeurs

| Règle | Ce qu'elle demande |
|---|---|
| Aucun produit hors de la section 12 | Les sections 1 à 11 d'une brique décrivent des fonctions ; le produit retenu n'apparaît que dans l'implémentation de référence, qui ne crée aucune exigence (cadre § 1.4). |
| Aucun doublon avec les exigences transversales | Une exigence des exigences transversales (B5) n'est pas répétée dans une brique ; la section 8 ne contient que ce qui l'étend ou la remplace, en citant l'exigence d'origine. |
| Une valeur non décidée est nommée, pas inventée | Elle s'écrit « valeur à fixer par » suivi de l'instance compétente, par exemple « durée de conservation : valeur à fixer par le comité d'architecture ». |
| Une norme se cite par sa référence publique | RFC 9700, OpenAPI 3, ISO 8601 ; jamais par le nom d'un produit qui l'applique. |

### Choisir l'effet sur la version

Le chiffre qui change dépend de ce que le changement casse, pas de sa taille (cadre § 1.3) ; en cas de doute, on retient le plus élevé.

| Changement | Effet | Pourquoi |
|---|---|---|
| Corriger une coquille dans la terminologie de la brique Identité et délégation | Correctif | Aucun effet visible pour une installation |
| Ajouter une exigence DEVRAIT ou PEUT | Mineur | Une installation conforme le reste |
| Préciser une exigence sans en changer la portée | Mineur | Ajout compatible |
| Ajouter une exigence DOIT ou NE DOIT PAS | Majeur | Une installation conforme peut ne plus l'être |
| Passer une exigence de DEVRAIT à DOIT | Majeur | Même raison ; une note de migration est fournie |
| Retirer ou réécrire une exigence DOIT ou NE DOIT PAS | Majeur | Peut casser une intégration existante |
| Modifier une interface ou un modèle de données | Majeur | Les appelants ont à s'adapter |

Pendant la première rédaction, les versions de travail restent en 0.x.y : un changement qui serait majeur fait passer de 0.1.0 à 0.2.0. Après la 1.0.0, une évolution est rédigée sous le numéro visé suivi de « -projet.n », puis « -candidate.n » : 1.1.0-projet.1, puis 1.1.0-candidate.1, pendant que la 1.0.0 reste seule opposable.

### Règles de rédaction

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| CTB-09 | DOIT | Une nouvelle exigence DOIT indiquer son niveau, son mode de vérification et son origine. | Revue | Cadre § 1.2 |
| CTB-10 | DOIT | Une demande qui ajoute ou durcit une exigence obligatoire DOIT proposer le test ou la preuve qui la vérifie. | Revue | Cadre § 1.2 |
| CTB-11 | DOIT | Une demande d'effet majeur DOIT être accompagnée d'une note de migration. | Revue | Cadre § 1.3 |
| CTB-12 | DEVRAIT | Une demande qui touche des systèmes en production DEVRAIT proposer leur vague d'application. | Revue | Cadre § 1.2 |
| CTB-13 | PEUT | Une demande PEUT être accompagnée d'une démonstration sur la GovTech Sandbox. | Test | Nouveau |

## Style

Une spécification de la TOGOSTACK se lit vite et ne se prête qu'à une seule interprétation : chaque section s'ouvre par sa conclusion, le reste la justifie.

| Règle | Ce qu'elle demande |
|---|---|
| Une phrase de conclusion en tête de section | Le lecteur pressé s'arrête là et a déjà la réponse. |
| Des phrases courtes, en français courant | Un sujet, un verbe, une idée. |
| Un tableau dès qu'il y a des rôles, des étapes ou des options | Un paragraphe ne compare pas trois options ; une liste à intertitres en gras devient un tableau. |
| Les mots du glossaire | Un terme commun renvoie au glossaire (A5) au lieu d'être redéfini ; la section « Terminologie » d'une brique ne garde que ses termes propres. On écrit « agent public » ou « agent IA », jamais « agent » seul. |
| Un sigle développé à sa première apparition | « l'Agence nationale de la cybersécurité (ANCy) » ; un code de livrable est nommé en clair à sa première mention : « la politique de mise en conformité de l'existant (F11) ». |
| Des mots-clés normatifs en capitales | DOIT, NE DOIT PAS, DEVRAIT, NE DEVRAIT PAS, PEUT, dans la colonne Niveau et dans l'énoncé, et seulement dans un texte normatif ; jamais dans un guide, une explication ou un exemple. |
| Des rôles et des institutions, jamais de noms de personnes | « le rapporteur du groupe de travail », pas son nom. |
| Des sources citées | Ce qui vient de GovStack est cité avec son lien ; ce qui est proposé est marqué « Nouveau » ; une loi est citée avec son numéro et sa date complète. |
| Un ton sobre | Ni tiret cadratin, ni formule, ni slogan ; un identifiant technique en police à chasse fixe, comme `togostack-bb-identite`. |

| Préférer | Éviter |
|---|---|
| La brique journalise chaque délivrance de jeton | Il est important que la brique puisse garantir une traçabilité optimale |
| Dans le délai fixé pour la classe de service | Dans les meilleurs délais |
| Un agent IA inscrit au registre des agents IA | Une IA |
| Le serveur d'identité | Keycloak (hors section 12) |
| Un agent public ; un agent IA | Un agent |
| DOIT, NE DOIT PAS, DEVRAIT, PEUT, en capitales | Il faudrait, il est souhaitable, idéalement ; « doit » en minuscules |
| Le système NE DOIT PAS conserver le jeton | Le système DOIT ne jamais conserver le jeton |

Dans le dépôt, une spécification est écrite en Markdown, une section par titre ; les tableaux d'exigences gardent les colonnes du cadre ; un schéma est fourni avec sa source modifiable, pour pouvoir être corrigé par un autre que son auteur.

## Licence et droits

Une contribution est publiée sous la licence de la TOGOSTACK, fixée par la politique de licence et de réutilisation (H6) ; en contribuant, on accepte cette publication.

| Point | Règle |
|---|---|
| Ce que le contributeur accepte | Que sa contribution soit publiée, modifiée et réutilisée sous la licence de la TOGOSTACK, ouverte pour les spécifications à l'image de GovStack. |
| Ce qu'il certifie | Qu'il a le droit de céder ce qu'il apporte : texte qu'il a écrit ou que son employeur l'autorise à verser, extrait d'une source dont la licence le permet, cité avec sa source. |
| Ce qu'il garde | La mention de sa contribution dans l'historique des versions, au nom de son organisation. |
| Ce qui n'est pas accepté | Un texte ou un code soumis à une licence incompatible, un extrait de norme payante recopié, un contenu protégé par le secret d'un marché. |
| Prestataires | Les documents produits pour l'État au titre d'un marché suivent les règles de contribution des prestataires fixées par la politique de licence et de réutilisation (H6) et les clauses du marché. |

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| CTB-14 | DOIT | Le contributeur DOIT accepter la publication de sa contribution sous la licence de la TOGOSTACK et certifier avoir le droit de la céder. | Revue | Nouveau |
| CTB-15 | DOIT | Tout extrait d'une source extérieure DOIT être cité avec sa source et sa licence. | Revue | Nouveau |

## Listes de contrôle

Une contribution qui passe la liste de contrôle est recevable ; le secrétariat utilise la même liste pour sa revue de forme.

### Avant de déposer une demande

- ☐	Aucune demande semblable n'est déjà ouverte.

- ☐	La demande ne porte que sur un seul changement.

- ☐	La spécification et sa version sont citées exactement.

- ☐	Chaque exigence touchée est citée par sa référence complète.

- ☐	Chaque mot-clé normatif est en capitales, dans la colonne Niveau et dans l'énoncé.

- ☐	Le motif s'appuie sur un fait vérifiable.

- ☐	Le texte actuel et le texte proposé sont côte à côte.

- ☐	L'effet sur la version est indiqué et justifié ; la note de migration est jointe s'il est majeur.

- ☐	Les tests à créer ou à modifier sont indiqués.

- ☐	Les systèmes en production touchés sont nommés, ou la mention « aucun » figure.

- ☐	Les intérêts sont déclarés ; la mention de licence est acceptée.

- ☐	Aucune donnée personnelle réelle, aucun secret, aucun nom de produit hors section 12.

### Avant de soumettre une spécification de brique

La liste suit les treize sections du gabarit (cadre § 1.4) ; une spécification ne passe en revue que si toutes les cases sont cochées.

| N° | Section | À vérifier |
|---|---|---|
| 1 | Description | ☐ Identifiant, version, état, classe de service, spécifications héritées avec leur version exacte, équivalent GovStack avec sa version. <br> ☐ Ce que la brique fait et ce qu'elle ne fait pas. <br> ☐ Dépendances vers les autres briques |
| 2 | Historique des versions | ☐ Chaque version a ses contributeurs et son commentaire. <br> ☐ Chaque changement est marqué « cassant » ou « non cassant » |
| 3 | Terminologie | ☐ Seuls les termes propres à la brique ; les autres renvoient au glossaire (A5) |
| 4 | Fonctions clés | ☐ Chaque fonction est décrite sans produit. <br> ☐ Aucune exigence dans cette section |
| 5 | Exigences fonctionnelles | ☐ Une obligation par exigence. <br> ☐ Niveau, fonction clé et vérification renseignés. <br> ☐ Numérotation FR continue, sans réemploi |
| 6 | Interfaces de service | ☐ Décrites en OpenAPI, ou par renvoi à une norme publique. <br> ☐ Chaque point d'accès renvoie aux exigences qu'il sert |
| 7 | Interfaces pour les agents IA | ☐ Outils du connecteur MCP (Model Context Protocol), effet et droits requis. <br> ☐ Carte A2A (protocole Agent2Agent) si la brique héberge un agent IA. <br> ☐ Liste des fonctions fermées aux agents IA |
| 8 | Exigences transversales propres | ☐ Seulement ce qui étend ou remplace les exigences transversales (B5), avec l'exigence d'origine. <br> ☐ Aucune exigence intangible modifiée |
| 9 | Structures de données | ☐ Ressources, champs obligatoires, règles de validation. <br> ☐ Lien avec le modèle commun |
| 10 | Enchaînements | ☐ Au moins un parcours de bout en bout. <br> ☐ Au moins un cas d'échec et de reprise. <br> ☐ Traces indiquées à chaque étape |
| 11 | Variantes par profil de déploiement | ☐ Hébergé, Standard, Confidentiel, Périphérie. <br> ☐ Variante embarquée ou mention de son absence |
| 12 | Implémentation de référence | ☐ Produit, version, configuration, installation. <br> ☐ Tableau de maturité, exigence par exigence. <br> ☐ Aucune exigence nouvelle |
| 13 | Tests et ressources | ☐ Chaque exigence DOIT ou NE DOIT PAS reliée à un test ou à une preuve. <br> ☐ Guides, cas d'usage et décisions cités |

- ☐	Les exemples utilisent des données fictives.

- ☐	Les valeurs non décidées sont écrites « valeur à fixer par » suivi de l'instance compétente.

- ☐	Ce qui vient de GovStack est cité avec son lien.

## Exemples

Les exemples sont tirés de la brique Identité et délégation (`togostack-bb-identite` 0.1.0).

### Une bonne et une mauvaise exigence

La bonne exigence se vérifie par un test ; la mauvaise mélange quatre obligations, dont aucune ne se vérifie, et nomme un produit.

|  | Bonne exigence | Mauvaise exigence |
|---|---|---|
| Rédaction | FR-16 · DOIT · Le jeton délégué DOIT être limité à une brique destinataire nommée et à une durée courte, fixée par la section 8 · KF5 · Test | La brique doit être sécurisée, performante et conviviale, utiliser Keycloak et gérer correctement les délégations des agents IA |
| Une seule obligation | Oui : la portée du jeton | Non : sécurité, performance, ergonomie, produit, délégation |
| Vérifiable | Oui : un test présente le jeton à une autre brique et vérifie le refus | Non : « sécurisée » et « correctement » ne se mesurent pas |
| Sans produit | Oui | Non : Keycloak relève de la section 12 |
| Valeur à fixer | Renvoyée à la section 8, où elle est nommée | Aucune |
| Comment la corriger | Rien à corriger | La découper en exigences distinctes, chacune avec son test ; retirer le produit ; renvoyer la sécurité générale à `togostack-cfr` |

### Une demande de modification complète

La mairie de Golfe 1, administration pilote, constate que des habitants ne savent pas quels agents IA agissent en leur nom ; elle demande que la consultation des délégations devienne obligatoire.

| Rubrique | Contenu |
|---|---|
| Référence | DM-bb-identite-0007 |
| Titre | FR-18 devient obligatoire |
| Demandeur | Service informatique de la mairie de Golfe 1 ; responsable de la sécurité des systèmes d'information. Aucun intérêt à déclarer |
| Spécification visée | `togostack-bb-identite` 0.1.0 |
| Éléments touchés | `togostack-bb-identite-0`.1.0#FR-18 ; section 10, enchaînement de l'assistant de courrier ; section 13, tests |
| Type de changement | Modification d'une exigence |
| Motif | Lors du pilote, des usagers ont demandé à voir et à retirer les délégations accordées à l'assistant de courrier. Sans cette fonction, un usager ne peut pas mettre fin à une délégation qu'il ne reconnaît pas, ce qui contredit le principe de validation humaine |
| Texte actuel | FR-18 · DEVRAIT · La brique DEVRAIT offrir à l'usager la consultation et le retrait des délégations en cours en son nom · KF5 · Test |
| Texte proposé | FR-18 · DOIT · La brique DOIT offrir à l'usager la consultation et le retrait des délégations en cours en son nom · KF5 · Test |
| Effet sur la version | Majeur : une installation conforme à la 0.1.0 peut ne plus l'être. La brique étant à l'état « Projet », la version passe de 0.1.0 à 0.2.0 |
| Note de migration | Les installations ajoutent une page de consultation des délégations et l'interface de retrait ; aucune donnée n'est à migrer |
| Effet sur la conformité | Le test de FR-18 devient bloquant ; un test de retrait est ajouté : après retrait, le jeton délégué est refusé à la vérification suivante |
| Effet sur l'existant | Aucun système en production n'émet encore de jeton délégué ; vague V0 proposée |
| Liens | FR-21 et FR-28 de la même brique ; contrat natif IA (B6) |
| Licence | Acceptée |

Suite donnée : la brique étant à l'état « Projet », le groupe de travail décide et intègre le changement dans la version de travail 0.2.0. Le texte passe ensuite, avec le reste de la brique, les revues ordinaires et l'avis de l'Agence nationale d'identification (ANID) avant de pouvoir devenir Candidate. La réponse motivée est publiée avec la demande.
