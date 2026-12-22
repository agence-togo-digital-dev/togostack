# Présentation, objet et périmètre

`togostack-vision` · Version `1.0.0` · `togostack-presentation` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Le gouvernement natif IA est la doctrine que l'État togolais se donne pour ses services publics : des services conçus pour que des agents IA y travaillent au nom des usagers et des agents publics, sous leur contrôle. L'IA y prépare, l'humain y décide, et chaque action se trace.

Cette doctrine sert l'ambition que l'Agence Togo Digital (ATD) s'est fixée pour 2027 : passer d'une digitalisation par projets à une digitalisation structurée autour de capacités mutualisées. Son outil de mise en œuvre est la TOGOSTACK, présentée dans un document distinct (A10).

| Aujourd'hui : la dématérialisation | Demain : le gouvernement natif IA |
|---|---|
| L'usager remplit un formulaire en ligne et fournit à nouveau des pièces que l'État détient déjà | L'usager formule sa demande ; les données déjà connues de l'État sont reprises, avec son accord quand il est requis |
| Chaque administration construit son application, son identification, ses échanges | Chaque administration assemble des briques communes, spécifiées et testées une seule fois |
| L'agent public instruit seul, dossier par dossier | Un agent IA prépare le dossier et cite ses sources ; l'agent public décide et signe |
| Les connaissances de l'administration sont dispersées dans des documents | Elles sont validées, classées et servies avec leur source |
| Un service en ligne exclut ceux qui n'ont ni smartphone, ni connexion, ni français écrit | Le service est rendu par tous les canaux : guichet assisté, voix, langues nationales, SMS (messages courts), USSD (menus par codes courts), hors connexion |

Cinq garde-fous valent partout. L'IA prépare, l'humain décide. Un agent IA n'a jamais plus de droits que la personne qu'il sert. Chaque action laisse une trace. Toute démarche reste possible sans IA, au guichet et hors connexion. Les données de l'État restent sous son contrôle.

Il est demandé aux décideurs d'adopter cette doctrine comme référence commune de l'État, de la reprendre dans l'exposé des motifs du décret d'avis conforme visé pour septembre 2027, et de la mettre à l'épreuve dès les premiers usages de 2027.

## Objet et état

Ce document dit ce qu'est le gouvernement natif IA, ce que l'État en attend et ce qu'il s'interdit ; il donne le sens de tous les autres livrables.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-vision` |
| Livrable | A1 du catalogue, Vision et doctrine du gouvernement natif IA |
| Version | 1.0.0 |
| État | Publiée |
| Mise à jour | 22 décembre 2026 ; validé (V1) |
| Documents liés | Présentation de la TOGOSTACK (A10, `togostack-presentation`), qui décrit l'outil ; exigences transversales (B5) et contrat natif IA (B6), qui traduisent la doctrine en exigences |

Ce texte de doctrine ne contient aucune exigence numérotée et ne crée aucune obligation par lui-même. Ses engagements sont traduits en exigences vérifiables dans les exigences transversales (B5) et le contrat natif IA (B6) ; chacun renvoie aux exigences qui l'appliquent.

Le texte écrit « agent public » pour la personne qui travaille dans l'administration, et « agent IA » pour le programme qui agit pour une personne. Les autres termes ont le sens que leur donne le glossaire (A5).

## La doctrine

### Définition

Un gouvernement natif IA conçoit ses services pour que des agents IA puissent y agir au nom des usagers et des agents publics, avec des droits délégués, des traces et une validation humaine. Ses services sont construits dès le départ pour être utilisés par des agents IA, au lieu de recevoir l'IA après coup.

La définition tient en trois éléments, tous nécessaires :

| Élément | Ce qu'il veut dire |
|---|---|
| Des services ouverts aux agents IA | Chaque fonction d'un système public peut être appelée par un agent IA, par une interface décrite et publiée, sans développement spécifique. Un service qui ne s'utilise qu'à travers un écran conçu pour un humain n'est pas natif IA, même s'il est en ligne. |
| Une action toujours rattachée à une personne | Un agent IA agit pour un usager ou un agent public identifié, avec au plus ses droits, et chaque trace le dit. Un agent IA n'a pas d'autorité propre : il n'a que celle qu'on lui délègue, pour une tâche et pour une durée. |
| Un humain qui décide | Ce qui touche aux droits d'une personne est décidé et motivé par un agent public ; l'agent IA le prépare. La responsabilité de l'administration reste entière, que le dossier ait été préparé par un humain ou par une machine. |

Le gouvernement natif IA prolonge une idée formulée il y a quinze ans : l'État ne délivre plus seulement des services finis, il offre aussi des capacités que d'autres assemblent. L'éditeur américain Tim O'Reilly l'a résumée ainsi :

« Dans ce modèle, l'État est un rassembleur et un facilitateur, plutôt que le premier acteur de l'action civique. » (Tim O'Reilly, « Government as a Platform », Innovations, vol. 6, n° 1, MIT Press, 2011, p. 13-40 ; texte original : « In this model, government is a convener and an enabler rather than the first mover of civic action. » ; traduction de l'ATD)

O'Reilly oppose ce modèle à ce que le politiste Donald Kettl appelle le « gouvernement distributeur automatique » : un État qui fixe d'avance le menu des services, et où l'usager ne peut que choisir parmi eux. La dématérialisation numérise le distributeur ; elle ne change pas sa logique.

Le natif IA franchit une étape de plus. Dans l'État plateforme d'O'Reilly, ce sont surtout des développeurs et des entreprises qui assemblent les capacités publiques. Dans le gouvernement natif IA, ce sont aussi des agents IA qui les assemblent, demande par demande, pour le compte d'un usager ou d'un agent public. Les services sont donc lisibles par une machine, et chaque assemblage reste sous le contrôle d'une personne identifiée : c'est l'objet des trois éléments ci-dessus.

Quatre idées reçues sont à écarter.

| Idée reçue | Ce qu'il en est |
|---|---|
| Un assistant conversationnel posé sur un site existant | S'il ne peut rien faire d'autre que répondre, sans accès aux services ni aux données de l'administration, il ajoute une interface sans changer le service. |
| Des décisions automatiques | L'agent IA prépare ; un agent public décide et motive (engagement 1). |
| Le remplacement de l'agent public | Son travail change : moins de recherche et de ressaisie, plus d'examen, de décision et de relation avec l'usager. |
| La dépendance à un fournisseur d'IA | Le modèle est remplaçable, et les données restent sous le contrôle de l'État (engagements 8 et 10). |

Trois âges de l'administration aident à situer cette ambition.

| Âge | Ce que voit l'usager | Ce que fait l'administration | Limite |
|---|---|---|---|
| Papier | Un guichet, des formulaires, des pièces justificatives | Saisit, vérifie et archive à la main | Lenteur, déplacements, pièces perdues |
| Dématérialisé | Un formulaire en ligne, des pièces à téléverser | Traite le même dossier, à l'écran | Le circuit est numérisé, pas repensé ; chaque projet reconstruit les mêmes fonctions |
| Natif IA | Une demande exprimée simplement, par le canal de son choix | Réutilise les données qu'elle détient, fait préparer le dossier par un agent IA, décide | Exige des briques communes, des données fiables et des garde-fous : c'est l'objet de la TOGOSTACK |

Le Togo n'a pas à franchir ces âges l'un après l'autre. Les systèmes déjà en production donnent la base : l'e-ID, identité numérique nationale ; le réseau sécurisé inter-administration (RSIA) ; le guichet national des démarches administratives digitalisées (GNDAD), guichet en ligne des usagers ; GouvCheck, service de vérification des documents. Le natif IA s'y adosse au lieu de les remplacer, et la TOGOSTACK organise ce rattachement.

### Ce qui change par rapport à la dématérialisation

La dématérialisation numérise un circuit ; le natif IA change qui fait quoi dans ce circuit, et sur quelles données.

| Rupture | Avant | Après | Ce qui la rend possible |
|---|---|---|---|
| La donnée réutilisée plutôt que redemandée | L'usager fournit des pièces que l'État détient déjà | L'administration lit la donnée dans son registre de référence, avec l'accord de l'usager quand il est requis | Registres et référentiels, médiateur d'échange, consentement |
| L'agent IA prépare, l'agent public décide | L'agent public instruit chaque dossier de bout en bout | L'agent IA rassemble, vérifie et propose ; l'agent public valide, motive et signe | Contrat natif IA, workflow avec validation humaine, signature |
| La connaissance servie avec sa source | Textes et procédures sont dispersés | Une base de connaissance validée répond en citant ses sources | Base de connaissance fédérée, catalogue des données |
| Les briques partagées plutôt que les projets isolés | Chaque projet refait son identification, ses échanges, son paiement | Chaque administration assemble des briques communes, spécifiées une fois | Spécifications de briques, distribution de référence |
| Le service par tous les canaux | En ligne, ou au guichet sur papier | En ligne, au guichet assisté par un agent public, par la voix, en langue nationale, par SMS ou USSD | Patrons de service, canal assisté, architecture embarquée |
| Des garde-fous appliqués à l'exécution | La sécurité dépend de chaque application | Droits, plafonds et traces s'appliquent à l'exécution, quelle que soit la réponse du modèle | Identité et délégation, passerelle de modèles, registre des agents IA, sûreté de l'IA |

### Onze engagements

La doctrine tient en onze engagements de l'État ; chacun est traduit en exigences vérifiables des exigences transversales (B5) et du contrat natif IA (B6), citées dans la dernière colonne.

Les engagements complètent les huit principes directeurs (B2) : les principes disent comment construire, les engagements disent ce que l'État promet aux usagers et aux agents publics.

| N° | Engagement | Ce que cela veut dire | Exigences qui l'appliquent |
|---|---|---|---|
| 1 | L'IA prépare, l'humain décide | Une décision qui touche aux droits d'une personne est prise et motivée par un agent public. Toute action irréversible passe par une validation humaine que l'agent IA ne peut pas contourner | AGT-12, IA-04 |
| 2 | Toute décision se conteste devant un humain | L'usager sait qu'il échange avec un agent IA ; il peut demander un interlocuteur humain et contester auprès d'un agent public toute décision préparée par l'IA | AGT-09, AGT-13 |
| 3 | Jamais plus de droits que la personne servie | Un agent IA agit avec l'identité déléguée de l'usager ; un sous-agent IA n'a jamais plus de droits que l'agent IA qui l'a lancé | IA-03, AGT-03, SEC-03 |
| 4 | Chaque action laisse une trace | On peut établir après coup quel agent IA a fait quoi, pour qui, avec quelles données ; le journal ne peut pas être modifié | IA-05, SEC-08, SEC-13 |
| 5 | Une réponse cite sa source | Un agent IA ne s'appuie que sur une connaissance validée par son producteur, et dit d'où elle vient | AGT-07, IA-06, DAT-03 |
| 6 | Aucune démarche ne dépend de l'IA seule | Toute fonction offerte à un agent IA reste accessible par l'interface ordinaire ; toute démarche reste réalisable sans agent IA | QUA-04, IA-08 |
| 7 | Personne n'est laissé de côté | Canal assisté au guichet, SMS et USSD, interfaces traduisibles en langues nationales, service rendu hors connexion sur les sites isolés | QUA-13, QUA-14, ARC-09, DEP-08 |
| 8 | Les données de l'État restent sous son contrôle | Données personnelles et sensibles hébergées au Togo ; aucun fournisseur de modèle ne réutilise les données de l'administration ; tout appel à un modèle passe par la passerelle nationale | DAT-12, AGT-14, AGT-02 |
| 9 | Mutualiser sans centraliser | Chaque donnée reste sous la responsabilité de l'administration qui la produit. Une brique commune ne crée aucun droit d'accès nouveau : pouvoir appeler un service ne vaut ni base légale, ni convention de partage, ni consentement | DAT-01, DAT-08 ; Médiateur d'échange, § 2.2 |
| 10 | Une règle, plusieurs produits possibles | Une spécification décrit une fonction, jamais un produit ; le logiciel et le modèle peuvent être remplacés, et les données exportées | ARC-06, AGT-06, DAT-09 |
| 11 | On part de l'existant, sans le dispenser de la règle | Les systèmes en production sont rattachés aux briques et mis en conformité selon une trajectoire, sans être remplacés d'office ; leur existence ne vaut pas conformité | Vagues V0 à V2 du cadre de spécification (B4) ; politique de mise en conformité de l'existant (F11) |

### Bénéfices attendus

Chaque bénéfice attendu est associé à un indicateur et au cas d'usage qui permettra de le mesurer. La situation de départ sera relevée avant le pilote, avec l'état des lieux de l'existant (A8).

| Pour qui | Bénéfice attendu | Indicateur proposé | Où le mesurer |
|---|---|---|---|
| Usager | Moins de pièces à fournir, parce que l'État réutilise ce qu'il sait déjà | Nombre de pièces demandées par démarche | Démarche d'un citoyen au guichet (D3) ; démarches prioritaires du GNDAD |
| Usager | Des délais plus courts, parce que l'instruction est préparée | Délai entre le dépôt et la décision | Démarche d'un citoyen au guichet (D3) ; service d'une commune en profil Hébergé (D5) |
| Usager | Un service accessible sans smartphone, sans connexion ou sans lire le français | Part des démarches faites au guichet assisté, par SMS, USSD ou voix | Accueil vocal en langue nationale sur un site isolé (D6) |
| Agent public | Moins de temps passé à rechercher, ressaisir et rédiger | Temps de traitement d'un courrier ou d'un dossier | Courrier administratif assisté (D2) |
| Agent public | Des réponses plus sûres, parce qu'elles citent leur source | Part des réponses préparées par l'IA validées sans correction | Courrier administratif assisté (D2) ; assistant réglementaire interne (D4) |
| Administration | Ne plus reconstruire ce qui existe ailleurs | Briques réutilisées par projet ; coût d'un projet comparé à un projet isolé | Tableau de bord d'adoption (I5) |
| Petite administration | Offrir un service numérique sans rien exploiter sur place | Délai et coût de mise en service en profil Hébergé | Service d'une commune en profil Hébergé (D5) ; modèle économique de la mutualisation (A9) |
| État | Des achats comparables et un marché ouvert à plusieurs éditeurs | Nombre de logiciels conformes par brique | Catalogue des logiciels, connecteurs et agents IA conformes (F9) |
| État | Une meilleure maîtrise des risques et des données | Incidents, dérogations en cours, part des agents IA homologués | Registre des dérogations (F8) ; tableau de bord d'adoption (I5) |
| Administration | Des services mis en service plus vite, parce que les briques existent déjà | Délai entre le cadrage et la mise en service d'un projet | Projets soumis à revue d'architecture en 2027 |
| Usager | Une aide immédiate sur ses démarches en ligne | Part des demandes de support traitées par l'assistant agentique sans escalade ; satisfaction | Assistant agentique de support du GNDAD |

### Limites assumées et garde-fous

Les limites du natif IA sont connues ; la doctrine les nomme et place en face de chacune un garde-fou inscrit dans le système, et non dans la seule vigilance des utilisateurs.

| Limite | Ce qui peut arriver | Garde-fou | Où il est fixé |
|---|---|---|---|
| L'IA se trompe | Un modèle produit une réponse fausse mais plausible | Réponse sourcée ; connaissance validée ; décision humaine ; réévaluation avant tout changement de modèle | AGT-07, DAT-03, AGT-12, AGT-11 |
| Certaines fonctions ne se délèguent pas | Une signature, une sanction, un acte irréversible confiés à un agent IA | Liste des fonctions fermées aux agents IA dans chaque brique ; validation humaine obligatoire | Gabarit de brique, section 7 ; IA-04 |
| Un contenu peut détourner un agent IA | Un document ou un message contient des consignes cachées | Tout contenu lu est traité comme une donnée, jamais comme une consigne | IA-11, AGT-08 |
| Un agent IA peut s'emballer | Boucles, appels en cascade, coûts imprévus | Plafonds d'étapes, de sous-agents IA et de dépense ; limitation du débit | AGT-04, IA-07 |
| Dépendance à un fournisseur | Un fournisseur de modèle change ses conditions, ou réutilise les données | Passerelle nationale ; modèle remplaçable ; interdiction de réutilisation ; hébergement au Togo | AGT-02, AGT-06, AGT-14, DAT-12 |
| Données personnelles | Un accès sans base légale ou sans accord de la personne | Finalité déclarée, données limitées, consentement vérifié, analyse d'impact ; contrôle de l'Instance de protection des données à caractère personnel (IPDCP) | DAT-08, DAT-13 ; brique Consentement |
| Usagers éloignés du numérique | Une partie de la population ne peut pas utiliser un service en ligne | Canal assisté au guichet ; SMS, USSD, voix | QUA-13, QUA-14 ; patrons de service et d'interface (B11) |
| Langues nationales | La qualité des modèles en éwé, en kabiyè et dans les autres langues n'est pas acquise | Des modèles ouverts entraînés sur des données togolaises : le projet Voix du Togo, porté par le Togo AI Lab, collecte auprès des locuteurs au moins 50 heures de voix validées et 6 000 phrases traduites par langue, en commençant par l'éwé, le kabiyè et le moba. Évaluation par langue avant toute ouverture d'un service vocal ; le français reste disponible | Projet Voix du Togo ; banc d'évaluation des modèles (G8) ; ARC-09 |
| Connexion et énergie | Sites isolés, coupures de réseau ou de courant | Profil Périphérie : service hors connexion, resynchronisation sans perte | DEP-08 ; architecture embarquée (B12) |
| Capacité des administrations | Peu d'administrations ont les équipes pour exploiter une pile complète | Profil Hébergé : instances partagées et cloisonnées, rien à exploiter sur place | DEP-03 ; service d'une commune en profil Hébergé (D5) |
| Base de connaissance incomplète | Un agent IA ouvert sur un domaine mal documenté répond mal | Aucun agent IA ouvert sur un périmètre dont la base n'est pas peuplée et validée | AGT-05 ; guide de peuplement de la base de connaissance (E3) |
| Agents IA mal suivis en exploitation | Dérive de la qualité, des coûts ou des temps de réponse sans que personne ne le voie | Observabilité de l'IA : traçabilité, coûts et performances de chaque agent IA, dans la supervision centralisée | Brique Observabilité et sûreté de l'IA |

---

## Ce qu'est la TOGOSTACK

### Pourquoi la TOGOSTACK

La TOGOSTACK part d'un constat : l'État togolais se numérise projet par projet, et chaque projet reconstruit seul ce dont tous ont besoin. Il s'agit désormais de construire une fois des capacités communes, et d'obliger chacun à s'en servir.

Quatre difficultés reviennent d'un projet à l'autre.

| Difficulté constatée | Ce qu'elle coûte | Réponse de la TOGOSTACK |
|---|---|---|
| Chaque projet refait l'identification, les échanges, le paiement, la signature | Des délais et des budgets consommés à reconstruire l'existant ; des usagers qui ont autant de comptes que de services | Des briques communes, spécifiées une fois, réutilisées par tous |
| Les systèmes ne se parlent pas | L'usager porte lui-même ses pièces d'une administration à l'autre | Un médiateur d'échange obligatoire entre administrations, des registres de référence |
| Les choix techniques dépendent de chaque prestataire | Des systèmes captifs d'un éditeur, difficiles à faire évoluer ou à remplacer | Des règles qui décrivent des fonctions, jamais des produits ; des tests publics de conformité |
| Les recommandations ne s'imposent à personne | Des écarts qu'aucune autorité ne peut corriger | Un décret, un avis conforme de l'ATD et des clauses de marché |

À ces difficultés anciennes s'ajoute un besoin nouveau : l'intelligence artificielle. Des agents IA vont agir dans les systèmes publics. Sans règles communes, chaque administration les brancherait à sa façon, avec ses propres droits, ses propres traces et ses propres risques. La TOGOSTACK fixe ces règles une fois pour toutes, conformément à la doctrine du gouvernement natif IA (A1).

La TOGOSTACK naît de la rencontre entre une méthode internationale, GovStack, et des constats faits sur les services publics togolais.

| Source | Ce qu'elle apporte |
|---|---|
| GovStack, pour la méthode | GovStack est une initiative internationale née en 2020, pendant la pandémie de COVID-19, à l'initiative de quatre organisations : l'Union internationale des télécommunications (UIT), la coopération allemande (GIZ), l'Estonie et l'alliance Digital Impact Alliance (DIAL). Elle est aujourd'hui conduite par le ministère allemand de la Coopération (BMZ), la GIZ, l'Estonie, l'UIT et DIAL. Sa mission : donner aux organisations publiques et privées les outils et le savoir pour numériser les services publics à grande échelle. Elle publie des spécifications de briques réutilisables, un bac à sable, des formations et un contrôle de conformité. |
| Les constats | Le Togo dispose déjà de plateformes en service : l'identité numérique e-ID, le réseau sécurisé inter-administration (RSIA), le guichet national des démarches administratives digitalisées (GNDAD), guichet en ligne des usagers, les attestations vérifiables GouvCheck, le portail Service Public ; le programme de digitalisation accélérée de l'administration publique (PDAAP) poursuit la dématérialisation des démarches. Chacune a été construite dans son propre projet, avec ses propres choix. Les administrations qui se numérisent n'ont pas de règle commune pour s'y raccorder, et les entreprises qui leur vendent des logiciels n'ont pas de référentiel public qui dise ce qui est attendu d'elles. Enfin, une partie des usagers n'a ni smartphone, ni connexion stable, ni accès au français écrit. |
| Les besoins | Huit ministères numérisent leurs démarches prioritaires dès 2027 : sans règles communes, ce seraient huit façons de faire de plus. Avant cette vague, il faut donc des briques partagées, une façon unique de les raccorder, et une autorité qui vérifie qu'on les respecte. Il faut aussi encadrer l'arrivée des agents IA dans les systèmes publics avant qu'ils ne s'y installent sans règle, et rendre les services accessibles dans les langues nationales et hors connexion. |

La TOGOSTACK reprend la méthode de GovStack : des briques définies par leurs fonctions et leurs interfaces, un gabarit commun de spécification, des exigences graduées, des tests de conformité, un bac à sable. Elle s'en écarte sur cinq points, détaillés à la section 1.5.

| GovStack | TOGOSTACK |
|---|---|
| Un référentiel international, volontaire, neutre vis-à-vis des États | Un référentiel national, rendu opposable par décret et appliqué par l'ATD |
| Aucune brique d'intelligence artificielle | Une famille de briques d'IA et un contrat natif IA que toute brique respecte |
| Des spécifications indépendantes de tout existant | Un rattachement explicite aux plateformes en service (e-ID, RSIA, GNDAD, GouvCheck, Service Public) et aux réalités locales |
| Un déploiement supposé connecté | Un profil Périphérie et une architecture embarquée pour les sites isolés ; les langues nationales et la voix |
| Un socle commun à tous les secteurs | Des extensions sectorielles : la santé est proposée en premier, l'agriculture vient ensuite |

Elle sert aux administrations, qui assemblent au lieu de reconstruire ; aux usagers, qui retrouvent les mêmes garanties partout ; aux entreprises togolaises du numérique, qui disposent de règles publiques, d'une GovTech Sandbox et d'une certification pour vendre à l'État ; aux partenaires techniques et financiers, qui financent des projets compatibles entre eux.

### Ce qu'elle est

La TOGOSTACK est le référentiel national d'architecture numérique de l'État : un ensemble de règles publiques, de briques réutilisables et de tests, qui dit comment toute administration construit et achète ses services numériques, et qui deviendra opposable par décret.

Elle ne se réduit ni à un logiciel unique, ni à une plateforme confiée à un seul opérateur. L'ATD la définit comme « un socle technologique national ouvert et réutilisable », construit sur le modèle GovStack ; elle se compose de six volets.

| Volet | Ce qu'il contient | Livrables du catalogue |
|---|---|---|
| Architecture de référence et spécifications | L'architecture, les profils de déploiement, les spécifications des briques et leurs exigences | Familles A à D |
| Portail TOGOSTACK | Le catalogue des briques, la documentation, les spécifications et les guides développeurs ; l'accès aux environnements de test | Familles A à F et J ; catalogue des logiciels conformes (F9) |
| Distribution TOGOSTACK | Le dépôt de référence et ses versions, les composants et connecteurs réutilisables, l'installation automatisée et les tests de conformité | Dépôt de référence (G1), distribution versionnée (G2), suites de tests (F2 à F4) |
| GovTech Sandbox | Des environnements d'expérimentation et d'intégration : API (interfaces de programmation), kits de développement, données synthétiques, outils de test ; un petit État simulé | Bac à sable, émulateurs, jeux de données et démonstrateurs (G3 à G6) |
| Formation et certification | La formation et la certification des professionnels ; la qualification des entreprises, des intégrateurs et de leurs solutions | Parcours de formation (I1) ; catalogue des logiciels conformes (F9) ; certification des acteurs tiers (F10) |
| Ouverture aux entreprises et aux développeurs | L'accompagnement des startups, des entreprises de services numériques et des développeurs ; une communauté de pratique | Communauté de pratique (I3) ; dispositif de support (I4) |

S'y ajoutent les textes qui lui donnent sa force juridique (famille H), publiés par leur voie officielle.

### Ce qu'elle contient

Le cœur de la TOGOSTACK est fait de plusieurs briques : chacune est une fonction réutilisable, décrite par ses interfaces et vérifiable par des tests.

Le regroupement en cinq ensembles est proposé pour faciliter la lecture ; le catalogue présente toutes les briques au même plan.

| Ensemble | Briques | Ce qu'il apporte |
|---|---|---|
| Confiance et identité | Identité et délégation ; Autorisations fines ; Signature électronique ; Habilitation des tiers ; Consentement ; Portefeuille et attestations vérifiables | Savoir qui agit, pour qui, avec quels droits et avec quel accord |
| Échanges et services | Médiateur d'échange ; Guichet et workflow ; Paiements ; Messagerie et notifications | Faire circuler demandes et données entre administrations, et avec l'usager |
| Données et connaissance | Catalogue et gouvernance des données ; Lac, produits de données et décisionnel ; Registres et référentiels ; Base de connaissance fédérée ; Information géographique ; Archivage électronique | Disposer de données fiables, situées, conservées et servies avec leur source |
| Intelligence artificielle | Passerelle de modèles et d'outils ; Registre des agents IA ; Concepteur d'agents IA et de serveurs MCP (Model Context Protocol) ; Observabilité et sûreté de l'IA | Concevoir, inscrire, faire fonctionner et surveiller les agents IA |
| Travail des agents publics | Bureau de travail et gestion électronique des documents (GED) | Donner à l'agent public un espace de travail et de documents commun |

Le périmètre des briques est proposé et reste à arrêter (DA-19).

Chaque brique publie un dossier de sept pièces, identique d'une brique à l'autre : spécification, contrat d'interface, descripteur pour les agents IA, schémas de données, tests, implémentation de référence, guide d'intégration. Le descripteur pour les agents IA est la pièce qui permet à un agent IA d'utiliser la brique.

Autour des briques, la TOGOSTACK fixe 66 exigences transversales et un contrat natif IA de 27 exigences, des cas d'usage de référence qui montrent les briques à l'œuvre, et des extensions sectorielles, dont la santé, proposée en premier (DA-21).

### Comment elle est construite

La TOGOSTACK sépare la règle du produit : la spécification décrit ce que fait une fonction, et le produit retenu n'en est que l'implémentation de référence, remplaçable (DA-14).

Quatre mécanismes en découlent.

| Mécanisme | Ce qu'il apporte |
|---|---|
| Des exigences graduées | Chaque règle porte un niveau, obligation, recommandation ou option, et dit comment on la vérifie : par un test, une revue ou un audit. |
| Des tests plutôt que des audits sur mesure | Une administration ou un éditeur prouve sa conformité en passant une suite de tests publique. |
| Une logique de produit, pas de projet | Chaque plateforme a un responsable produit, une feuille de route, un carnet de demandes priorisé et un plan de versions annuel ; une version majeure sort chaque trimestre, les correctifs de sécurité à tout moment. La démarche consiste à produire vite, expérimenter, mettre en service et améliorer en continu. |
| Quatre profils de déploiement | Une brique offre les mêmes interfaces quel que soit son lieu d'exécution ; seuls changent l'hébergement et l'exploitant. |

| Profil | Pour qui | En pratique |
|---|---|---|
| Hébergé | Petites administrations, communes | L'administration utilise des instances partagées où ses données sont cloisonnées ; elle n'exploite rien sur place |
| Standard | Administrations dotées d'une équipe informatique | L'administration exploite sa propre pile, raccordée aux briques communes |
| Confidentiel | Systèmes qui traitent des données classifiées | Aucune donnée classifiée ne sort de l'installation ; les traces restent sur place |
| Périphérie | Sites isolés, à connexion ou alimentation instables | Le service est rendu hors connexion, puis resynchronisé sans perte |

Une administration peut changer de profil sans refaire ses agents IA ni sa base de connaissance.

### Ce qu'elle reprend de GovStack, et ce qu'elle ajoute

La TOGOSTACK reprend la méthode de GovStack et ses quatre volets ; elle y ajoute ce qu'un référentiel international et volontaire ne peut pas porter : des briques d'IA, la force obligatoire et l'ancrage dans les systèmes togolais.

GovStack est une initiative internationale qui publie des spécifications de briques réutilisables pour les services publics numériques. Ses textes sont volontaires et neutres vis-à-vis des produits.

| Volet GovStack | Ce qu'il contient | Ce qu'en fait la TOGOSTACK |
|---|---|---|
| GovSpecs | Architecture, exigences transversales, 14 spécifications de briques, cas d'usage, patrons de service | Reprend la structure et le gabarit ; ajoute les briques d'IA |
| GovTest | Bac à sable et implémentation de référence | Reprend, sous la forme de la tranche verticale pilote |
| GovLearn | Guide de mise en œuvre et formations | Adapte aux quatre profils de déploiement |
| GovMarket | Contrôle de conformité et liste des logiciels conformes | Reprend, et y adosse l'avis conforme |

Les apports propres de la TOGOSTACK sont les suivants.

| Apport | Pourquoi | Où il se trouve |
|---|---|---|
| Des briques d'IA | GovStack n'a aucune brique pour la passerelle de modèles, le registre des agents IA, le concepteur d'agents IA, la base de connaissance ou la sûreté de l'IA | Ensemble « Intelligence artificielle », section 1.3 ; contrat natif IA |
| Un caractère opposable | Un référentiel volontaire ne change pas les achats ; un référentiel porté par un régulateur, l'ATD, si | Famille H : décret, acte de publication, clauses de marché ; procédure d'avis conforme |
| Un ancrage dans l'existant | Le Togo a déjà des systèmes en production ; les ignorer créerait des doublons | État des lieux de l'existant (A8) ; politique de mise en conformité de l'existant (F11) |
| Les réalités du terrain | Connexion instable, langues nationales, usagers sans smartphone | Profil Périphérie ; architecture embarquée (B12) ; patrons de service et d'interface (B11) |
| Des extensions sectorielles | Chaque secteur a ses référentiels et ses acteurs privés | Famille J ; la santé proposée en premier, avec FHIR (Fast Healthcare Interoperability Resources) comme format d'échange |

Des quatorze briques GovStack, huit ont une brique TOGOSTACK équivalente, trois sont ajoutées par cette version, deux sont rattachées à un autre livrable et une, la place de marché, est écartée.

### Ancrage togolais

La TOGOSTACK part des plateformes déjà en service, du programme 2027 de l'ATD et des institutions en place ; elle les relie à ses briques au lieu de les remplacer.

En 2027, l'ATD organise son action en cinq axes. La TOGOSTACK est le premier ; les quatre autres en sont les premiers terrains d'application, et plusieurs portent déjà la doctrine du gouvernement natif IA.

| Axe du programme 2027 | Ce qu'il apporte à la doctrine | Lien avec la TOGOSTACK |
|---|---|---|
| 1. Opérationnalisation de la TOGOSTACK | Le socle commun : architecture, distribution, GovTech Sandbox, portail, certification, relations avec les entreprises du numérique | C'est la TOGOSTACK elle-même |
| 2. Modernisation du GNDAD | Le premier usage natif IA à grande échelle : un assistant agentique qui aide les usagers du guichet dans leurs démarches, adossé à une base de connaissance de support, en service minimal dès mars 2027 | Brique Guichet et workflow ; base de connaissance ; registre des agents IA ; engagements 1 à 5 de la doctrine (A1) |
| 3. Gestion des produits numériques | Le passage de la logique de projet à la logique de produit, avec une version majeure par trimestre | Méthode de construction, section 1.4 ; plateformes existantes, ci-dessous |
| 4. Régulation de la digitalisation | La force obligatoire : décret, avis conforme, homologation, dérogations, audits, registre national des systèmes d'information | Famille H ; famille F ; section 1.7 |
| 5. Maintenance, supervision et résilience | La continuité du service et l'observabilité de l'IA : traçabilité, coûts et performances des agents IA | Exigences QUA ; brique Observabilité et sûreté de l'IA ; résilience, exploitation et support (B9) |

Plusieurs plateformes publiques sont déjà en service et rendent chaque jour des services aux usagers et aux administrations. La TOGOSTACK rattache chacune à une brique au lieu de la remplacer, en fait l'implémentation de référence quand elle répond aux exigences, et fixe la trajectoire de mise en conformité quand elle s'en écarte. Le tableau donne, pour chaque plateforme, son rôle actuel, la brique à laquelle elle se rattache et l'avancement de ce rattachement.

| Plateforme | Rôle actuel | Brique de rattachement | Avancement du rattachement |
|---|---|---|---|
| e-ID | Identité fondamentale des personnes, opérée par l'Agence nationale d'identification (ANID) | Identité et délégation, pour l'authentification ; l'identité fondamentale reste à l'e-ID | Rattachement décrit dans la spécification de la brique Identité et délégation ; lien avec l'e-ID à décider (DA-36) |
| RSIA | Réseau sécurisé inter-administration : échanges entre administrations, adossés à l'infrastructure à clés publiques (PKI) nationale | Médiateur d'échange | Implémentation de référence proposée (DA-22) ; couverture des exigences à mesurer ; son existence ne vaut pas certification |
| PDAAP | Programme de digitalisation accélérée de l'administration publique : dématérialisation des démarches | Guichet et workflow | Voir l'état des lieux de l'existant (A8) |
| GouvCheck | Attestations vérifiables | Portefeuille et attestations vérifiables | Implémentation de référence proposée |
| Service Public : web, mobile et messagerie instantanée | Point d'entrée de l'usager vers les services publics | Guichet et workflow ; patrons de service et d'interface (B11) | Produit suivi par l'axe 3 ; voir l'état des lieux de l'existant (A8) |
| GNDAD | Guichet national des démarches administratives digitalisées : le guichet en ligne où les usagers accomplissent leurs démarches | Guichet et workflow | En modernisation (axe 2) |
| GED | Gestion électronique des documents | Bureau de travail et GED ; Archivage électronique | Produit suivi par l'axe 3 |
| Progiciels de gestion administrative et de pilotage de projets | Gestion administrative et pilotage de projets | Plateforme applicative de référence (G9) | Produits suivis par l'axe 3 |
| Géoportail | Information géographique | Information géographique | Produit suivi par l'axe 3 ; candidat à l'implémentation de référence |
| Langues du Togo | Ressources pour les langues nationales | Passerelle de modèles ; banc d'évaluation des modèles (G8) ; accueil vocal en langue nationale (D6) | Produit suivi par l'axe 3 |
| Journal officiel | Publication des textes officiels | Base de connaissance fédérée, comme source de référence des textes | Produit suivi par l'axe 3 |
| Registres de l'État | Données de référence : personnes, entreprises, territoires | Registres et référentiels | À inventorier dans l'état des lieux de l'existant (A8) |

Les produits Voyage et Destination Togo, aussi suivis par l'axe 3, sont des services sectoriels qui consomment les briques sans en fournir.

Les rôles précis des institutions relèvent de la charte de gouvernance (A2) et de la convention entre opérateurs (H5) ; le tableau donne la répartition actuelle.

| Institution | Rôle vis-à-vis de la TOGOSTACK |
|---|---|
| ATD, régulateur | Régulateur de la TOGOSTACK : publie le référentiel, rend les avis conformes, accorde les dérogations. Pilote aussi l'architecture de référence, la production des spécifications, la régulation, les standards, les audits et la cartographie des systèmes d'information ; gouverne les versions de la distribution et le référentiel de certification. La réalisation technique, l'intégration et l'exploitation reviennent aux équipes et opérateurs compétents |
| Togo AI Lab, Société d'infrastructures numériques (SIN) | Opérateurs de la TOGOSTACK ; la répartition avec l'ATD sera fixée par la convention entre opérateurs (H5) ; la convention entre l'ATD et le Togo AI Lab reste à signer |
| Agence nationale de la cybersécurité (ANCy) | Fixe les règles de sécurité ; homologue les systèmes exposés ou sensibles |
| ANID | Opère l'identité fondamentale, l'e-ID |
| Instance de protection des données à caractère personnel (IPDCP) | Contrôle la protection des données personnelles |

### Ce que l'opposabilité change

Avec le décret, la TOGOSTACK cesse d'être une recommandation : un projet numérique public devra s'y conformer, ou obtenir une dérogation écrite.

| Pour qui | Ce qui change |
|---|---|
| Administration | Son projet passe par un avis conforme de l'ATD, régulateur ; elle se voit attribuer un profil ; ses systèmes existants suivent une trajectoire de mise en conformité |
| Acheteur public | Les clauses de marché citent les identifiants des spécifications et le niveau de conformité exigé ; les offres sont jugées sur une grille commune |
| Éditeur, prestataire | Il prouve la conformité de son logiciel par des tests publics et peut figurer au catalogue |
| Partenaire technique et financier | Il finance des projets qui réutilisent les briques communes, plutôt que des systèmes isolés |
| Usager | Il retrouve les mêmes garanties dans toutes les administrations : identification, traces, recours à un humain |

Le décret ne cite aucune version technique : il rend opposables le cadre et la procédure d'avis, et c'est l'acte de publication du référentiel (H2) qui désigne les versions en vigueur. Les systèmes déjà en production disposent de délais : chaque exigence leur devient opposable dès la publication, douze mois après ou vingt-quatre mois après, selon sa vague.

La conformité se vérifie sur tout le cycle d'un projet. L'ATD n'attend pas le décret : dès 2027, tout nouveau projet de l'ATD passe une revue d'architecture, et la conformité est vérifiée à chaque étape, pas seulement à la mise en service.

| Étape du projet | Ce que la TOGOSTACK y apporte |
|---|---|
| Cadrage | Alignement sur les orientations nationales ; repérage des briques mutualisées réutilisables |
| Termes de référence et achat | Exigences TOGOSTACK intégrées aux termes de référence ; évaluation technique des offres |
| Conception | Revue du dossier d'architecture ; vérification des choix technologiques |
| Réalisation | Suivi des exigences ; traitement des écarts |
| Recette et mise en production | Tests de conformité ; avis applicable avant mise en service |
| Exploitation | Audits périodiques ; suivi des risques et des plans de remédiation |

Cinq outils appuient ce dispositif : le registre national des systèmes d'information, le référentiel des standards nationaux, l'outil de gestion de la conformité, le registre des dérogations et le tableau de bord de la régulation.

### Ce que la TOGOSTACK n'est pas

| Ce qu'elle n'est pas | Ce qu'il en est |
|---|---|
| Un produit ou un éditeur | Aucune spécification ne nomme un produit hors de sa section Implémentation de référence. |
| Une centralisation des données | Chaque donnée reste la propriété de l'administration qui la produit, et un seul système en fait référence. Le contrôle central du médiateur d'échange ne centralise pas les contenus. |
| Un remplacement des systèmes en place | Ils sont rattachés aux briques et mis en conformité progressivement. |
| Un label volontaire | Une fois le décret publié, la conformité conditionne l'avis de l'ATD, régulateur de la TOGOSTACK. |
| Un projet fermé | Les spécifications sont publiques et ouvertes aux contributions selon le guide de contribution (A4), sous une licence ouverte à fixer par la politique de licence et de réutilisation (H6) ; la part non publique, notamment pour le profil Confidentiel, reste à décider (DA-33). |

## Le déploiement en 2027

### Les étapes et le calendrier 2027

La TOGOSTACK suit six étapes, de la spécification à la généralisation. En 2027, elle passe du papier au service : première distribution en mai, premières certifications en juillet, décret en septembre.

| Étape | Ce qu'elle produit | Jalon 2027 |
|---|---|---|
| 1. Spécifier | Architecture, briques, interfaces et profils de déploiement | Janvier : architecture de référence et catalogue initial. Février : spécifications de la vague 1, portail et dépôt. Juin : corpus complet des spécifications |
| 2. Construire | Distribution de référence, composants, connecteurs, documentation | Mai : distribution v1.0 |
| 3. Expérimenter | GovTech Sandbox, déploiements pilotes, tests de conformité | Mars : GovTech Sandbox minimal et premiers déploiements pilotes |
| 4. Ouvrir | Ressources et environnements mis à la disposition des entreprises et des développeurs | Mai : ouverture de la GovTech Sandbox |
| 5. Certifier | Formation et certification des professionnels ; qualification des intégrateurs et des solutions | Juillet : premières certifications |
| 6. Généraliser | Déploiement dans les administrations ; évolution continue du socle | Septembre : décret visé ; quatrième trimestre : adoption et consolidation |

Douze spécifications, S-01 à S-12, sont prévues en 2027. Le catalogue les répartit entre ses livrables ; la correspondance proposée est la suivante.

| Spécification | Échéance | Livrables correspondants du catalogue |
|---|---|---|
| S-01 Identité, accès et délégation | Février | Briques Identité et délégation, Autorisations fines |
| S-02 Échanges et interfaces | Février | Brique Médiateur d'échange ; architecture d'interopérabilité (B3) |
| S-03 Base de connaissance fédérée | Février | Brique Base de connaissance fédérée |
| S-09 Profils de déploiement | Février | Profils de déploiement (B7) |
| S-04 Données | Avril | Briques Catalogue, Lac et décisionnel, Registres et référentiels ; modèle commun de données et de connaissance (B10) |
| S-05 Plateforme d'agents IA | Avril | Briques Passerelle de modèles, Registre des agents IA, Concepteur d'agents IA |
| S-06 Socle applicatif de l'administration | Avril | Brique Bureau de travail et GED ; plateforme applicative de référence (G9) |
| S-10 Sécurité et sûreté de l'IA | Avril | Sécurité et sûreté de l'IA (B8) ; brique Observabilité et sûreté de l'IA |
| S-11 Résilience, exploitation et support | Avril | Résilience, exploitation et support (B9) |
| S-07 Guichet, workflow et signature | Juin | Briques Guichet et workflow, Signature électronique |
| S-08 Information géographique | Juin | Brique Information géographique |
| S-12 Distribution et conformité | Juin | Familles F et G |

Six briques du catalogue n'ont pas de spécification dans le plan de 2027 : Habilitation des tiers, Consentement, Paiements, Messagerie, Portefeuille et Archivage. Elles conditionnent l'extension santé et l'ouverture aux acteurs privés ; leur calendrier reste à fixer.

Le pilote est clos avant le décret, parce qu'un texte ne peut pas rendre opposable un référentiel qui n'a pas été éprouvé. Le calendrier 2027 le permet : pilotes en mars, distribution en mai, corpus complet en juin, décret en septembre. La marge est de trois mois ; tout retard sur les spécifications de la vague 1 la réduit d'autant.

### Les déploiements pilotes

Les pilotes de mars 2027 éprouvent au moins trois profils de déploiement et mettent à l'épreuve la doctrine du gouvernement natif IA.

| Cas | Profil | Ce qu'il éprouve dans la TOGOSTACK |
|---|---|---|
| Assistant agentique de support du GNDAD | Hébergé (proposé) | Base de connaissance, registre des agents IA, passerelle de modèles, observabilité de l'IA |
| Courrier administratif assisté (D2) | Standard (proposé) | Bureau de travail, plateforme applicative, base de connaissance, signature |
| Service d'une commune en profil Hébergé (D5) | Hébergé | Cloisonnement des instances partagées ; bureau, connaissance, guichet |
| Accueil vocal en langue nationale sur un site isolé (D6) | Périphérie | Architecture embarquée, modèles locaux, resynchronisation |

Les cas D2, D5 et D6 sont des propositions du catalogue ; ils seront remplacés par les démarches prioritaires du GNDAD et par les administrations pilotes que l'ATD prévoit d'identifier en décembre 2026. Le pilote est conçu pour être rejoué dans la GovTech Sandbox : démonstration, implémentation de référence et support de formation.

### Ce qui est attendu de chacun

Chaque acteur a une action à mener avant le décret ; la répartition définitive relève de la charte de gouvernance (A2).

| Acteur | Ce qui est attendu |
|---|---|
| Ministre | Porter la doctrine et le projet de décret ; rendre les arbitrages structurants |
| Direction technique de l'ATD | Valider le programme 2027, ses cinq axes, ses jalons et ses cibles ; désigner les responsables des chantiers et des produits ; arbitrer les choix d'architecture structurants et les ressources |
| Gouvernance digitale de l'ATD | Piloter les spécifications et la régulation ; faire de la revue d'architecture la règle pour tout nouveau projet ; tenir le registre des systèmes d'information |
| Togo AI Lab, SIN et équipes de réalisation | Construire la distribution, la GovTech Sandbox et les pilotes ; conclure la convention entre opérateurs |
| Secrétaires généraux des ministères de la vague 1 | Désigner un responsable données ; inscrire leurs démarches prioritaires |
| Directeurs des systèmes d'information | Déclarer leurs systèmes pour l'état des lieux ; préparer le choix de leur profil |
| ANCy, ANID, IPDCP | Relire les exigences de sécurité, d'identité et de données personnelles |
| Partenaires techniques et financiers | Aligner leurs financements sur les briques communes |
| Éditeurs, intégrateurs, startups | Utiliser la GovTech Sandbox ; contribuer aux groupes de travail ; préparer la certification de leurs professionnels et la qualification de leurs solutions |
