# État des lieux de l'existant

`togostack-existant` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Plusieurs plateformes publiques sont en service et rendent chaque jour des services aux usagers et aux administrations : l'identité numérique e-ID, le réseau sécurisé inter-administration (RSIA), le guichet national des démarches administratives digitalisées (GNDAD) et son portail service-public.gouv.tg, la vérification des documents GouvCheck. Cet état des lieux les recense, rattache chacun à une brique de la TOGOSTACK et relève ses écarts avec les exigences transversales.

Trois constats en ressortent.

| Constat | Ce qu'il veut dire |
|---|---|
| Le socle d'échange et d'identité existe | L'e-ID couvre plus de 6 millions de personnes et le RSIA relie déjà les premières administrations sur un modèle fédéré. Les briques Identité et Médiateur ont donc une implémentation de référence en service ; il reste à mesurer leur couverture des exigences. |
| Le guichet est en place, les briques qui l'entourent le sont moins | Le GNDAD porte plus de cent démarches en ligne, mais la signature, le paiement, la messagerie et les registres de référence qu'il mobilise ne sont pas encore décrits comme des briques communes. |
| Aucun système n'est encore natif IA | Aucune plateforme recensée ne publie de connecteur pour les agents IA, et les exigences de classe de service, de traces au format commun et de distribution automatisée ne sont pas encore appliquées. Cet écart est le plus général, et le plus attendu, puisque le contrat natif IA (B6) est nouveau. |

| Ensemble | Systèmes en service | Briques concernées | Situation |
|---|---|---|---|
| Identité et échanges | e-ID, RSIA, Keycloak, Active Directory | Identité et délégation ; Médiateur d'échange | Implémentations de référence en service ; couverture des exigences à mesurer |
| Services aux usagers | GNDAD, service-public.gouv.tg, GouvCheck | Guichet et workflow ; Portefeuille et attestations | En service ; briques d'appui (signature, paiement, messagerie) à décrire |
| Travail des agents publics | Gestion électronique des documents (GED), Odoo Administration, Odoo PMO | Bureau de travail et GED ; Backend métier ; Archivage | En service |
| Données de référence | État civil, registre social, registres des entreprises, du fisc et de la sécurité sociale | Registres et référentiels | Dispersés ; peu sont exposés comme registres de référence |
| Santé | DHIS2, dossier patient électronique (pilote), systèmes d'information hospitaliers | Extension santé ; Lac et produits de données | Socle statistique en place ; dossier patient en déploiement |

## Objet et état

Ce document décrit les systèmes d'information publics déjà en production qui relèvent du périmètre de la TOGOSTACK, dit à quelle brique chacun se rattache et quel rôle il y joue, et relève ses écarts avec les exigences transversales (`togostack-cfr`) et le contrat natif IA (`togostack-cfr-ia`).

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-existant` |
| Livrable | A8 du catalogue, État des lieux de l'existant |
| Version | 1.0.0 |
| État | Publiée |
| Mise à jour | 22 décembre 2026 ; validé (V1) |
| Documents liés | Cadre de spécification (B4) et exigences transversales (B5) ; briques Identité et délégation et Médiateur d'échange ; Présentation de la TOGOSTACK (A10) ; politique de mise en conformité de l'existant (F11) |

Cet état des lieux ne remplace pas un audit : un écart y est relevé à partir de ce que l'on sait du système, et ne vaut ni constat de non-conformité, ni avis conforme. Il ne fixe pas non plus les délais de mise en conformité, qui relèvent de la politique de mise en conformité de l'existant (F11).

L'état des lieux décrit la situation au 14 décembre 2026. Il est tenu à jour dans le registre national des systèmes d'information, selon les règles de la section 7.

## Méthode

### Périmètre

Entre dans l'état des lieux tout système public en production ou en pilote qui remplit une fonction d'une brique de la TOGOSTACK, ou qui détient des données de référence pour plusieurs administrations.

| Cas | Règle |
|---|---|
| Inclus | Les plateformes nationales mutualisées, les registres de l'État, les systèmes sectoriels qui seront raccordés à un espace de données sectoriel, en commençant par la santé. |
| Exclus | Les applications propres à une seule administration, sans fonction de brique ni donnée de référence ; elles relèvent du registre national des systèmes d'information, pas de cet état des lieux. |
| Consommateurs seulement | Les produits qui utilisent les briques sans en fournir, comme Voyage ou Destination Togo, sont cités sans fiche. |

### La fiche d'un système

Chaque système est décrit par la même fiche, pour que deux systèmes se comparent ligne à ligne.

| Rubrique | Ce qu'elle contient |
|---|---|
| Fonction | Ce que le système fait aujourd'hui, pour qui |
| Détenteur et opérateur | L'institution responsable du système et celle qui l'exploite au quotidien |
| Produit et version | Le logiciel, libre ou propriétaire, son éditeur et la version en production |
| Hébergement | Le lieu d'hébergement des données et des traitements |
| Usage | Usagers, administrations raccordées, volumes |
| Interfaces | Les interfaces de programmation (API) exposées, leur format, et les systèmes qui les appellent |
| Rattachement | La brique de la TOGOSTACK concernée et le rôle du système (section 1.3) |
| Écarts | Les exigences transversales non satisfaites ou non vérifiées (section 1.4) |

Une rubrique qui n'a pas pu être établie porte la mention « Non relevé ». Elle est complétée auprès du détenteur du système, puis vérifiée lors de l'audit de conformité.

### Les rôles d'un système dans la TOGOSTACK

Le rattachement à une brique ne dit pas seulement « où » se situe un système, mais aussi ce qu'il devient.

| Rôle | Sens | Conséquence |
|---|---|---|
| Implémentation de référence | Le système réalise la fonction de la brique pour tout l'État | Sa couverture des exigences est mesurée exigence par exigence dans la pièce 6 du dossier de brique ; ses écarts suivent une trajectoire F11 |
| Implémentation candidate | Le système réalise la fonction, mais d'autres options restent ouvertes | Il est comparé aux autres candidats avant d'être retenu |
| Source de référence | Le système détient une donnée qui fait autorité : personnes, entreprises, territoires | Il est exposé par la brique Registres et référentiels et lu à travers le médiateur (DAT-07) |
| Composant à raccorder | Le système remplit une fonction propre et a vocation à s'appuyer sur les briques communes | Il délègue l'identité, passe par le médiateur, publie son connecteur pour les agents IA |
| Consommateur | Le système utilise des briques sans en fournir | Il respecte les exigences d'usage des briques, sans fiche propre |

### La grille des écarts

Les écarts sont relevés sur les exigences DOIT et NE DOIT PAS qui pèsent le plus sur un système déjà en place. Chaque case prend l'une des cinq valeurs suivantes.

| Valeur | Sens |
|---|---|
| Conforme | L'exigence est satisfaite, au vu d'une preuve ou d'un fait établi |
| Partiel | La fonction existe, mais pas sous la forme exigée |
| Écart | L'exigence n'est pas satisfaite |
| À vérifier | L'information disponible ne permet pas de conclure |
| SANS OBJET | L'exigence ne s'applique pas à ce système |

## Vue d'ensemble

### Les systèmes recensés

Dix-sept systèmes ou familles de systèmes sont recensés. Le tableau donne leur rattachement ; les fiches des sections 3 à 5 en donnent le détail.

| Système | Fonction actuelle | Brique | Rôle |
|---|---|---|---|
| e-ID | Enregistrement biométrique et numéro d'identification unique des personnes | Identité et délégation ; Registres et référentiels | Source de référence de l'identité des citoyens |
| RSIA | Échanges sécurisés entre administrations, sur un modèle fédéré | Médiateur d'échange | Implémentation de référence |
| GNDAD | Guichet national des démarches administratives digitalisées : conception, publication et instruction des démarches en ligne | Guichet et workflow | Implémentation candidate |
| service-public.gouv.tg (web, mobile, WhatsApp) | Point d'entrée de l'usager vers les démarches en ligne | Guichet et workflow ; patrons de service (B11) | Composant du guichet |
| GouvCheck | Vérification de l'authenticité des documents officiels | Portefeuille et attestations vérifiables | Implémentation de référence proposée |
| Keycloak, Active Directory | Authentification des agents publics | Identité et délégation | Implémentation de référence |
| GED | Gestion électronique des documents | Bureau de travail et GED ; Archivage électronique | Composant à raccorder |
| Odoo Administration, Odoo PMO | Gestion administrative, pilotage des projets | Backend métier ; plateforme applicative (G9) | Implémentation candidate |
| E-SUP SIGN, infrastructure à clés publiques (PKI) gouvernementale | Signature électronique, certificats | Signature électronique | Implémentation de référence |
| GouvPay, paiement mobile | Encaissement des frais de démarche | Paiements | Implémentation candidate |
| Passerelles SMS (messages courts) et e-mail | Notifications aux usagers | Messagerie et notifications | À identifier |
| Géoportail | Information géographique | Information géographique | Implémentation candidate |
| Journal officiel | Publication des textes officiels | Base de connaissance fédérée | Source de référence des textes |
| Langues du Togo | Ressources pour les langues nationales | Passerelle de modèles ; banc d'évaluation (G8) | Composant à raccorder |
| Registres de l'État | Données de référence : personnes, ménages, entreprises, contribuables | Registres et référentiels | Sources de référence |
| DHIS2 | Système national d'information sanitaire | Extension santé ; Lac et produits de données | Composant à raccorder |
| Dossier patient électronique, systèmes hospitaliers | Dossier du patient dans les formations sanitaires | Extension santé | Composants à raccorder |

### La couverture des briques

Sur les briques du catalogue, sept ont déjà un système en service qui en réalise la plus grande part, six en ont un en partie, et neuf n'en ont aucun. Les briques sans existant sont presque toutes celles de l'intelligence artificielle et de la gouvernance des données.

| Brique | Existant | Couverture |
|---|---|---|
| Identité et délégation | e-ID, Keycloak, Active Directory | Réalisée ; délégation à un agent IA absente |
| Médiateur d'échange | RSIA | Réalisée |
| Guichet et workflow | GNDAD, service-public.gouv.tg | Réalisée |
| Portefeuille et attestations vérifiables | GouvCheck | Réalisée pour la vérification |
| Signature électronique | E-SUP SIGN, infrastructure à clés publiques (PKI) gouvernementale | Réalisée |
| Bureau de travail et GED | GED | En partie |
| Backend métier | Odoo Administration, Odoo PMO | Réalisée |
| Information géographique | Géoportail | Réalisée |
| Paiements | GouvPay, paiement mobile | En partie |
| Messagerie et notifications | Passerelles SMS (messages courts) et e-mail | En partie |
| Registres et référentiels | Registres de l'État, dispersés | En partie |
| Base de connaissance fédérée | Journal officiel, base de support du GNDAD en constitution | En partie |
| Lac, produits de données et décisionnel | DHIS2 pour la santé | En partie, pour un secteur |
| Autorisations fines | Aucun | Absente |
| Catalogue et gouvernance des données | Aucun | Absente |
| Archivage électronique | Aucun système d'archivage définitif identifié | Absente |
| Passerelle de modèles et d'outils | Aucun | Absente |
| Registre des agents IA | Aucun | Absente |
| Concepteur d'agents IA et de serveurs MCP (Model Context Protocol) | Aucun | Absente |
| Observabilité et sûreté de l'IA | Aucun | Absente |
| Habilitation des tiers ; Consentement | Ouverture du RSIA aux acteurs privés et outils de consentement annoncés | Absentes ; en préparation |

## Les plateformes du socle

### e-ID, l'identité fondamentale

L'e-ID attribue à chaque personne résidant au Togo, togolaise ou non, un numéro d'identification unique fondé sur ses données biométriques et démographiques. Le programme a été lancé en 2023 ; en septembre 2026, plus de 6 millions de personnes étaient enregistrées et la quasi-totalité avait reçu sa carte, la région de la Kara restant à couvrir.

| Rubrique | Valeur |
|---|---|
| Fonction | Enrôlement biométrique, attribution du numéro d'identification unique, délivrance de la carte, vérification de l'identité |
| Détenteur et opérateur | Agence nationale d'identification (ANID) |
| Produit et version | Non relevé |
| Hébergement | Non relevé |
| Usage | Plus de 6 millions de personnes enregistrées (septembre 2026), pour environ 8 millions d'habitants |
| Interfaces | Vérification d'identité par les administrations, les banques et les services sociaux ; protocole d'authentification en ligne non relevé |
| Rattachement | Identité et délégation : source de l'identité des citoyens, l'authentification passant par la brique ; Registres et référentiels : identifiant de référence des personnes |

Écarts relevés. La brique Identité suppose que le citoyen s'authentifie en ligne par l'e-ID (FR-05) et que ses attributs d'état civil soient lus à chaque authentification. Le protocole par lequel l'e-ID authentifie un citoyen pour un service en ligne, et les attributs qu'il transmet, sont à établir ; tant qu'ils ne le sont pas, SEC-02 et DAT-16 restent à vérifier. Le registre social des personnes et des ménages utilise déjà l'e-ID comme clé unique, ce qui en fait le premier registre aligné sur DAT-16.

### RSIA, le médiateur d'échange

Le Réseau sécurisé inter-administration relie les administrations selon un modèle fédéré : chaque institution garde ses données et expose ses services par un serveur de sécurité local ; les échanges sont authentifiés, journalisés et traçables ; un registre des services sert à découvrir les services et d'en contrôler l'accès. Il a été conçu et déployé à partir de 2024.

| Rubrique | Valeur |
|---|---|
| Fonction | Échange de données entre administrations, registre des services, contrôle des accès, journalisation |
| Détenteur et opérateur | Agence Togo Digital (ATD) pour l'infrastructure ; contrôle juridique par l'Instance de protection des données à caractère personnel (IPDCP) ; coordination par un comité de pilotage national |
| Produit et version | Modèle X-Road et PKI nationale ; version non relevée |
| Hébergement | Non relevé |
| Usage | 15 institutions publiques au pilote lancé fin 2024, dont l'Office togolais des recettes (OTR), la Caisse nationale de sécurité sociale (CNSS), l'Institut national d'assurance maladie (INAM) et le ministère de la Justice ; plus de 25 visées fin 2025 ; nombre actuel non relevé |
| Interfaces | Serveurs de sécurité, registre des services ; ouverture à des acteurs privés régulés (télécommunications, banques, assurances) annoncée pour fin 2026 |
| Rattachement | Médiateur d'échange : implémentation de référence |

Écarts relevés. Le RSIA réalise déjà les fonctions centrales du médiateur. La spécification de la brique Médiateur d'échange liste huit domaines où sa couverture reste à instruire : membres et services, transport, annuaire, preuves, supervision, publication d'événements, propagation de l'identité déléguée, articulation avec le point d'accès des tiers. Les deux derniers sont décisifs : le jeton d'un usager a besoin de traverser intact le serveur de sécurité pour qu'un agent IA agisse en son nom (SEC-03, IA-03), et les acteurs privés entrent par un point d'accès distinct, sur réseau dédié avec TLS mutuel (ARC-04, ARC-11). Les outils de gouvernance du consentement annoncés pour 2026 relèvent de la brique Consentement.

### GNDAD et service-public.gouv.tg, le guichet

Le GNDAD, guichet national des démarches administratives digitalisées, est la plateforme sur laquelle les démarches sont mises en ligne au titre du programme de digitalisation accélérée de l'administration publique (PDAAP). Il sert à concevoir une démarche (formulaire de début, processus, formulaires de traitement, paiement, notifications), à la publier et à l'instruire. Le portail service-public.gouv.tg, avec ses canaux mobile et WhatsApp, en est le point d'entrée pour l'usager ; les agents publics y instruisent les demandes.

Le portail comptait 101 démarches en ligne en décembre 2025, dont la renonciation et la réintégration dans la nationalité togolaise et le changement de nom. D'autres s'y ajoutent régulièrement, comme les copies d'actes d'état civil en pilote dans cinq communes depuis décembre 2025. Entre 2023 et 2024, plus de 400 000 demandes ont été traitées et environ 241 000 documents délivrés sous forme électronique. Au cours de sa première année, de juin 2022 à juin 2023, les passeports représentaient 85 % des demandes.

| Rubrique | Valeur |
|---|---|
| Fonction | Conception des démarches (formulaires, processus BPMN 2.0, formulaires de traitement et de paiement, modèles de notification), dépôt par l'usager, instruction par l'administration, délivrance |
| Détenteur et opérateur | Ministère chargé de la transformation numérique ; opérateur non relevé |
| Produit et version | Modules Xportal, Xflow, Xtraitement et P-Studio ; formulaires au format form.io ; éditeur, licence et versions non relevés |
| Hébergement | Non relevé |
| Usage | 101 démarches en ligne (décembre 2025) ; plus de 400 000 demandes en 2023-2024 |
| Interfaces | Authentification de l'usager, paiement, signature des documents délivrés, notifications, appels au RSIA : non relevés |
| Rattachement | Guichet et workflow : implémentation candidate ; le portail relève aussi des patrons de service (B11) |

Écarts relevés. Le GNDAD est le système le plus mobilisé de la TOGOSTACK : chaque démarche appelle l'identité, le paiement, la signature, la messagerie, et souvent un registre d'une autre administration. Les points à mesurer en priorité sont la délégation de l'authentification de l'usager à l'e-ID (SEC-01), le passage par le RSIA pour toute pièce détenue par une autre administration (ARC-03, DAT-07), la séparation entre le GNDAD et les briques qu'il utilise aujourd'hui en interne, et la description de ses interfaces au format OpenAPI (ARC-01). La règle du canal assisté (QUA-13) et l'accès par SMS (QUA-14) concernent directement le portail.

L'assistant IA du GNDAD. La modernisation du GNDAD comprend une base de connaissance de support et un assistant IA pour les agents publics, qui les aide à utiliser les outils et à traiter les demandes. Ce sera le premier usage natif IA à grande échelle, et le premier système soumis au contrat natif IA (B6) : inscription au registre des agents IA (AGT-01), passage par la passerelle de modèles (AGT-02), traces au format commun (IA-05), décision qui reste à l'agent public (AGT-12).

### GouvCheck, la vérification des documents

GouvCheck sert à vérifier l'authenticité d'un document officiel : acte de naissance, permis de conduire, attestation de travail, diplôme. L'application a été mise en place en 2024 par le ministère alors chargé de l'Économie numérique et de la Transformation digitale, pour lutter contre la falsification des documents.

| Rubrique | Valeur |
|---|---|
| Fonction | Émission d'une preuve d'authenticité attachée au document et vérification par un tiers |
| Détenteur et opérateur | Non relevé |
| Produit et version | CREDEBL ; version non relevée |
| Hébergement | Non relevé |
| Usage | Types de documents et volumes non relevés |
| Interfaces | Lien avec le GNDAD pour les documents qu'il délivre : non relevé |
| Rattachement | Portefeuille et attestations vérifiables : implémentation de référence proposée |

Écarts relevés. La brique Portefeuille couvre aussi la détention des attestations par l'usager et leur présentation sélective. Il reste à établir si GouvCheck délivre des attestations vérifiables au sens des normes ouvertes ou une simple vérification par code, ce qui décide de sa conformité à ARC-01 et ARC-06.

### L'identité des agents publics

Les agents publics s'authentifient aujourd'hui par Keycloak et l'Active Directory. Keycloak est l'implémentation de référence de la brique Identité pour l'authentification et la fédération.

| Rubrique | Valeur |
|---|---|
| Fonction | Authentification des agents publics, délivrance des jetons, fédération avec les annuaires |
| Détenteur et opérateur | Non relevé |
| Produit et version | Keycloak, version non relevée ; Active Directory |
| Usage | Administrations et applications raccordées : non relevées |
| Rattachement | Identité et délégation : implémentation de référence |

Écarts relevés. La délégation à un agent IA repose sur des fonctions de Keycloak qui ne sont pas encore stables : l'échange de jeton standard depuis la version 26.2, le jeton qui nomme l'agent IA en préversion dans la 26.8.0. La version déployée décide donc de ce qui est possible pour FR-13 à FR-15 de la brique et pour IA-03. Il reste aussi à savoir si l'Active Directory est commun à toutes les administrations ou propre à chacune.

### Le travail des agents publics

La GED, Odoo Administration et Odoo PMO sont gérés comme des produits, avec une version majeure par trimestre. Aucun environnement de bureau commun à toutes les administrations n'est recensé à ce jour.

| Système | Fonction | Brique | Produit et version |
|---|---|---|---|
| GED | Documents en cours de travail | Bureau de travail et GED ; versements vers l'Archivage | Non relevé |
| Odoo Administration | Gestion administrative | Backend métier ; plateforme applicative G9 | Odoo ; version non relevée |
| Odoo PMO | Pilotage des projets | Backend métier ; plateforme applicative G9 | Odoo ; version non relevée |

Écarts relevés. Ces produits sont aujourd'hui définis par leur logiciel. Leur rattachement suppose que les briques Bureau et Backend décrivent une fonction, faute de quoi Odoo ne serait plus remplaçable (ARC-06).

### Signature, paiement et messagerie

Trois fonctions sont utilisées par presque toutes les démarches en ligne, mais existent aujourd'hui sous des formes multiples.

| Fonction | Existant | Brique | Ce qui reste à établir |
|---|---|---|---|
| Signature électronique | E-SUP SIGN ; PKI gouvernementale | Signature électronique | Produits, opérateur, documents signés par le GNDAD |
| Paiement | GouvPay ; paiement mobile (T-Money, Flooz) | Paiements | Moyens de paiement acceptés par le GNDAD, rapprochement avec le Trésor |
| Notifications | Passerelles SMS (messages courts) et e-mail | Messagerie et notifications | Nombre de passerelles, opérateurs, modèles de message |

Le paiement mobile est le moyen de paiement le plus répandu au Togo, où le nombre de comptes dépasse celui des habitants ; il sert aussi aux transferts du programme national de protection sociale.

### Information géographique, textes et langues

| Système | Fonction | Brique | Rôle |
|---|---|---|---|
| Géoportail | Publication des données géographiques | Information géographique | Implémentation candidate ; produit, version et opérateur non relevé |
| Journal officiel | Publication des textes officiels | Base de connaissance fédérée | Source de référence des textes, que les agents IA citent |
| Langues du Togo | Ressources pour les langues nationales | Passerelle de modèles ; banc d'évaluation G8 ; cas d'usage D6 | Corpus et outils à décrire |

## Les registres de l'État

Les registres détiennent les données qui font autorité : qui est une personne, à quel ménage elle appartient, quelle entreprise existe, qui paie l'impôt. Ils sont tenus par des administrations différentes et, pour la plupart, ne sont pas encore exposés comme registres de référence.

| Registre | Détenteur | Données | État numérique | Rattachement |
|---|---|---|---|---|
| Identité des personnes (e-ID) | Agence nationale d'identification (ANID) | Numéro unique, données biométriques et démographiques | En service, plus de 6 millions d'enregistrés | Registre de référence des personnes |
| État civil | Communes ; tutelle non relevée | Naissances, mariages, décès | Copies d'actes en ligne en pilote dans cinq communes depuis décembre 2025 ; accès aux registres d'état civil par le RSIA, via le ministère de la Justice | Registre de référence ; lien avec l'e-ID à établir |
| Registre social des personnes et des ménages | Non relevé | Ménages, situation sociale | Intégré à partir de 2025 avec l'e-ID comme clé ; mise en service annoncée en 2026 | Registre de référence des ménages |
| Entreprises (RCCM) | CFE | Immatriculation, statuts, dirigeants | Non relevé | Registre de référence des entreprises |
| Contribuables | OTR | Identifiant fiscal, situation fiscale | Raccordé au RSIA | Registre de référence fiscal |
| Sécurité sociale | CNSS | Assurés, employeurs, cotisations | Raccordé au RSIA | Source de référence |
| Assurance maladie | INAM | Assurés, droits | Raccordé au RSIA | Source de référence ; extension santé |
| Agents de l'État | Non relevé | Carrière, affectation, paie | Non relevé | Source des annuaires de la brique Identité |
| Foncier et cadastre | Non relevé | Parcelles, titres | Non relevé | Registre de référence ; lien avec l'information géographique |

Écarts relevés. Pour qu'une donnée de référence soit lue dans son registre plutôt que recopiée (DAT-07), chaque registre a besoin d'un détenteur désigné (DAT-01), d'un seul système maître (DAT-06) et d'un service publié sur le RSIA. Trois registres l'ont déjà en partie, par leur raccordement au pilote du RSIA : fiscal, sécurité sociale, assurance maladie. Les identifiants nationaux ne sont pas encore communs : le registre social utilise l'e-ID, les autres registres ont leurs propres identifiants (DAT-16).

## Les systèmes de santé

La santé est proposée comme première extension sectorielle (DA-21). Le schéma retenu laisse chaque formation sanitaire libre de son logiciel de dossier médical, impose FHIR (Fast Healthcare Interoperability Resources) comme format d'échange et verse les informations du patient dans un dépôt central de l'espace santé. Il faut donc savoir quels logiciels sont déjà en usage.

| Système | Fonction | État | Rattachement |
|---|---|---|---|
| DHIS2 | Système national d'information sanitaire : entrepôt unique des données, saisie à tous les niveaux de la pyramide sanitaire | En service | Lac et produits de données pour l'analyse ; usage « analyse » de l'espace santé |
| Dossier patient électronique | Dossier médical dans les formations sanitaires, lié à l'identification biométrique | Pilote, passage à l'échelle engagé | Extension santé : logiciel à certifier, versement au dépôt central |
| Système d'information hospitalier de cinq hôpitaux | Admissions, diagnostics, prescriptions, suivi après la sortie ; intégration avec DHIS2 | Retenu en décembre 2024 avec le Fonds mondial ; éditeur YULCOM Technologies | Extension santé : logiciel à certifier |
| INAM | Assurance maladie | Raccordée au RSIA | Source de référence des droits ; acteur de l'espace santé |
| Autres logiciels de dossier médical | Formations sanitaires publiques et privées | Non relevé | Extension santé |

Écarts relevés. L'échange au format FHIR imposé par l'extension santé n'est établi pour aucun des systèmes connus ; la version de FHIR et les profils restent à fixer avec le ministère chargé de la Santé (DA-31). Le lien entre le dossier patient et l'e-ID est l'appui naturel de l'identification du patient (DAT-16) ; il est à documenter avant de dessiner le dépôt central.

## Les écarts avec les exigences

### Matrice des écarts

La matrice croise les six plateformes du socle avec les exigences DOIT et NE DOIT PAS qui pèsent le plus sur un système existant. Elle se lit avec la grille de la section 1.4.

| Exigence | e-ID | RSIA | GNDAD | GouvCheck | Keycloak | GED |
|---|---|---|---|---|---|---|
| ARC-01 API décrites en OpenAPI | À vérifier | À vérifier | À vérifier | À vérifier | Conforme (normes OpenID Connect, OIDC) | À vérifier |
| ARC-03 Échanges entre administrations par le médiateur | À vérifier | SANS OBJET | À vérifier | À vérifier | SANS OBJET | À vérifier |
| SEC-01, SEC-02 Authentification déléguée, OIDC | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier |
| SEC-03, IA-03 Droits vérifiés sur l'usager final, jeton délégué | SANS OBJET | À vérifier | À vérifier | À vérifier | Partiel | À vérifier |
| SEC-08, SEC-13 Journal au format commun, scellé | À vérifier | Partiel | À vérifier | À vérifier | À vérifier | À vérifier |
| DAT-06, DAT-07 Système maître, lecture au registre | Conforme | SANS OBJET | À vérifier | À vérifier | SANS OBJET | À vérifier |
| DAT-12 Hébergement au Togo | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier |
| DAT-16 Identifiants nationaux | Conforme | SANS OBJET | À vérifier | À vérifier | À vérifier | SANS OBJET |
| QUA-01, QUA-02 Classe de service, redondance testée | Écart | Écart | Écart | Écart | Écart | Écart |
| IA-01, IA-05 Connecteur pour les agents IA, traces des appels | Écart | Écart | Écart | Écart | Écart | Écart |
| DEP-07 Installation par la distribution | Écart | Écart | Écart | Écart | Écart | Écart |

Trois lignes sont en écart pour tous les systèmes, pour des raisons connues : la classification des services selon leur criticité est prévue pour janvier 2027 ; le contrat natif IA est nouveau ; la distribution de la TOGOSTACK n'existe pas encore. Ces écarts ne mettent pas en cause les systèmes ; ils mesurent le chemin à parcourir.

### Les écarts structurants

Cinq écarts conditionnent la suite plus que les autres, parce qu'ils touchent plusieurs systèmes à la fois.

| Écart | Pourquoi il conditionne la suite |
|---|---|
| L'authentification du citoyen | Tant que l'e-ID n'authentifie pas les citoyens en ligne par un protocole standard, chaque guichet garde ses propres comptes, et aucun agent IA ne peut agir au nom d'un usager. |
| Les échanges hors du RSIA | Toute pièce qu'une démarche obtient d'une autre administration sans passer par le RSIA échappe à la traçabilité et au contrôle d'accès communs. |
| Les registres non exposés | Sans registre de référence publié sur le RSIA, les démarches redemandent à l'usager des pièces que l'État détient déjà. |
| La délégation à un agent IA | Elle dépend à la fois de la version de Keycloak et de la traversée du RSIA par le jeton de l'usager ; aucun service au public ne peut s'appuyer sur un agent IA avant que ces deux points soient établis. |
| La résilience | Aucune plateforme n'a encore de classe de service déclarée ni de plan de reprise testé selon les exigences QUA ; les plus critiques, e-ID, RSIA et GNDAD, sont à traiter en premier. |

## De l'état des lieux à la mise en conformité

### Ce que l'état des lieux implique

Chaque écart relevé devient une ligne de la trajectoire de mise en conformité du système (F11). Les exigences DOIT et NE DOIT PAS deviennent opposables aux systèmes existants par vagues : V0 dès la publication, V1 douze mois après, V2 vingt-quatre mois après. L'ordre de traitement proposé suit les dépendances entre systèmes.

| Ordre | Système | Premier objectif |
|---|---|---|
| 1 | e-ID et Keycloak | Authentification des citoyens en ligne par un protocole standard ; version de Keycloak permettant la délégation |
| 2 | RSIA | Couverture des exigences de la brique Médiateur ; traversée du jeton de l'usager ; point d'accès des tiers |
| 3 | Registres de l'État | Un détenteur et un service publié sur le RSIA pour chaque registre de référence |
| 4 | GNDAD et service-public.gouv.tg | Authentification par l'e-ID ; pièces obtenues par le RSIA ; signature, paiement et messagerie séparés en briques |
| 5 | Assistant IA du GNDAD | Premier système conforme au contrat natif IA |
| 6 | Systèmes de santé | Inventaire complet des logiciels de dossier médical ; échanges au format FHIR |

### La tenue à jour

L'état des lieux devient la première version du registre national des systèmes d'information pour les systèmes du périmètre de la TOGOSTACK. Les règles suivantes le maintiennent exact.

| Réf. | Niveau | Règle | Vérification |
|---|---|---|---|
| EXI-01 | DOIT | Tout système public en production qui remplit une fonction d'une brique DOIT être inscrit à l'état des lieux, avec sa fiche et son rôle. | Audit |
| EXI-02 | DOIT | La fiche d'un système DOIT être tenue à jour par son détenteur et revue à chaque avis conforme, homologation ou audit qui le concerne. | Revue |
| EXI-03 | NE DOIT PAS | Un système NE DOIT PAS être désigné implémentation de référence d'une brique avant la mesure de sa couverture, exigence par exigence, dans la pièce 6 du dossier de brique. | Revue |
| EXI-04 | DOIT | Tout écart relevé sur une exigence obligatoire DOIT figurer dans la trajectoire de mise en conformité du système. | Audit |
| EXI-05 | DOIT | Un nouveau projet DOIT vérifier à l'état des lieux qu'aucun système en service ne remplit déjà la fonction qu'il prévoit de construire ; à défaut, il le justifie dans sa demande d'avis conforme. | Revue |
| EXI-06 | DEVRAIT | L'état des lieux DEVRAIT être publié sur le portail de la TOGOSTACK, à l'exception des informations dont la publication nuirait à la sécurité des systèmes. | Revue |
