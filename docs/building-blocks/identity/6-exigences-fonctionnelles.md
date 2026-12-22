# 6. Exigences fonctionnelles

## 6.1 Fédération (TogoConnect)

| Id | Exigence | Niveau |
|---|---|---|
| IDN-FED-01 | TogoConnect présente à l'usager les fournisseurs d'identité admis pour le niveau de garantie exigé par le service. | OBLIGATOIRE |
| IDN-FED-02 | TogoConnect restitue la même identité pivot quel que soit le fournisseur utilisé. | OBLIGATOIRE |
| IDN-FED-03 | TogoConnect calcule l'identifiant dérivé remis au service, à partir du NIU et du secteur du service. | OBLIGATOIRE |
| IDN-FED-07 | TogoConnect applique le référentiel des niveaux de garantie fixé par le régulateur, avec l'ANCy pour le volet sécurité. | OBLIGATOIRE |
| IDN-FED-04 | TogoConnect indique dans le jeton le niveau de garantie atteint et le type de fournisseur (fondationnel, dérivé, externe). | OBLIGATOIRE |
| IDN-FED-05 | TogoConnect assure la déconnexion unique. | RECOMMANDÉ |

## 6.2 Fournisseur d'identité fondationnel (ANID)

| Id | Exigence | Niveau |
|---|---|---|
| IDN-FON-01 | L'ANID expose un fournisseur OpenID Connect conforme au profil de la brique. C'est le seul canal d'authentification de l'usager auprès de l'ANID. | OBLIGATOIRE |
| IDN-FON-02 | L'usager s'authentifie sur une page de l'ANID : ses secrets ne transitent pas par l'ATD. | OBLIGATOIRE |
| IDN-FON-03 | L'ANID propose au moins un moyen par niveau de garantie qu'elle déclare couvrir. | OBLIGATOIRE |
| IDN-FON-04 | L'ANID expose par le RSIA les services `verify` et `getAttributes`, pour les vérifications sans usager présent. | OBLIGATOIRE |
| IDN-FON-05 | L'outil retenu par l'ANID (eSignet, Keycloak ou autre) relève de son choix. | OPTIONNEL |

## 6.3 Fournisseurs d'identité dérivés

| Id | Exigence | Niveau |
|---|---|---|
| IDN-DER-01 | Un fournisseur dérivé ne crée pas d'identité. À l'inscription, il vérifie la personne auprès de l'ANID et rattache son moyen d'authentification au NIU. | OBLIGATOIRE |
| IDN-DER-02 | Le niveau de garantie déclaré ne dépasse pas celui de la vérification initiale auprès de l'ANID. | OBLIGATOIRE |
| IDN-DER-03 | Le fournisseur respecte le même profil OpenID Connect et le même format d'identité pivot que l'ANID. | OBLIGATOIRE |

## 6.4 Fournisseur d'identité externe

| Id | Exigence | Niveau |
|---|---|---|
| IDN-EXN-01 | Les personnes sans NIU s'authentifient auprès d'un fournisseur fondé sur un document de voyage. | OBLIGATOIRE |
| IDN-EXN-02 | Le jeton signale que l'identité n'est pas adossée au registre de l'ANID. | OBLIGATOIRE |
| IDN-EXN-03 | Si la personne obtient ensuite un NIU, son identité externe peut y être rattachée. | RECOMMANDÉ |

## 6.5 Fournisseurs de service

| Id | Exigence | Niveau |
|---|---|---|
| IDN-SRV-01 | Le service déclare, lors de son raccordement, sa finalité, les attributs demandés et le niveau de garantie exigé. | OBLIGATOIRE |
| IDN-SRV-04 | Le service vérifie le niveau de garantie reçu avant d'ouvrir l'accès. | OBLIGATOIRE |

## 6.6 Période de transition

| Id | Exigence | Niveau |
|---|---|---|
| IDN-TRA-01 | Tant que la couverture de l'e-ID n'est pas complète, une identité de repli (carte nationale d'identité, passeport) est acceptée au niveau faible. | RECOMMANDÉ |
| IDN-TRA-02 | Une identité de repli est rattachée au NIU dès que la personne en obtient un, sans perte de ses dossiers. | OBLIGATOIRE |
| IDN-TRA-03 | La date de fin de la période de transition est fixée par [instance à désigner]. | OBLIGATOIRE |
| IDN-TRA-04 | Tout raccordement existant qui repose sur un secret partagé est recensé, puis migré vers un certificat ou une clé privée avant le [date à fixer par l'ATD et l'ANCy] ; passé cette date, il est suspendu. | OBLIGATOIRE |

## 6.7 Mandat et mode assisté

| Id | Exigence | Niveau |
|---|---|---|
| IDN-MAN-01 | Un mandat précise le mandant, personne physique ou morale, le mandataire, l'objet, la durée et le mode d'établissement. | OBLIGATOIRE |
| IDN-MAN-02 | Le lien parent-enfant enregistré par l'ANID vaut mandat pour les démarches concernant l'enfant. | RECOMMANDÉ |
| IDN-MAN-03 | Un agent de guichet agit sous sa propre identité professionnelle, avec l'accord de l'usager, recueilli et tracé. | OBLIGATOIRE |
| IDN-MAN-04 | Le mandant peut révoquer un mandat à tout moment. | OBLIGATOIRE |
| IDN-MAN-05 | Le jeton remis au service distingue la personne concernée et celle qui agit. | OBLIGATOIRE |

## 6.8 Usage par les agents IA

Section obligatoire du modèle de fiche. La brique Identité donne aux agents IA et aux serveurs MCP une identité propre, et leur délivre les jetons avec lesquels ils agissent pour un usager dans les autres briques.

| Id | Exigence | Niveau |
|---|---|---|
| IDN-AGT-01 | Chaque agent et chaque serveur MCP est enregistré auprès de TogoConnect, avec ses modes d'action, avant de recevoir un jeton. | OBLIGATOIRE |
| IDN-AGT-02 | Un jeton délégué est limité à une démarche et à une durée. | OBLIGATOIRE |
| IDN-AGT-03 | Un agent ne peut pas dépasser le niveau de garantie de la session de l'usager. | OBLIGATOIRE |
| IDN-AGT-04 | Les actes au niveau élevé exigent une confirmation de l'usager. | OBLIGATOIRE |

Un agent IA sans usager n'agit au nom de personne. Il reçoit un jeton propre, distinct du jeton délégué.

| Id | Exigence | Niveau |
|---|---|---|
| IDN-AGT-05 | Un agent IA sans usager agit sous sa propre identité, avec un jeton propre lié à son certificat. | OBLIGATOIRE |
| IDN-AGT-06 | Le jeton propre est limité à une tâche déclarée à l'enregistrement, aux données nécessaires à cette tâche et à une durée de [10] minutes au plus. | OBLIGATOIRE |
| IDN-AGT-07 | Une administration responsable répond de l'agent IA sans usager et désigne un superviseur, qui peut le faire suspendre sans délai. | OBLIGATOIRE |
| IDN-AGT-08 | Un agent IA sans usager ne prend aucune décision sur les droits d'une personne : il prépare ou signale, et un agent public décide. | OBLIGATOIRE |
| IDN-AGT-09 | Un jeton propre ne permet ni d'obtenir un jeton délégué, ni de demander une correspondance entre secteurs. | OBLIGATOIRE |
| IDN-AGT-10 | Chaque délivrance de jeton propre est journalisée avec l'agent, l'administration responsable et la tâche. | OBLIGATOIRE |

## 6.9 Mode contraint

Section obligatoire du modèle de fiche. En faible débit, l'authentification par USSD ou SMS (IDN-EXT-40) reste disponible. Hors ligne, la brique permet de vérifier une identité à partir de la carte e-ID.

| Id | Exigence | Niveau |
|---|---|---|
| IDN-HLG-01 | Un terminal habilité vérifie localement le QR code de la carte e-ID. | RECOMMANDÉ |
| IDN-HLG-03 | Une vérification hors ligne ne dépasse pas le niveau [substantiel]. | OBLIGATOIRE |

## 6.10 Facteurs d'authentification

Ces exigences s'appliquent à chaque fournisseur d'identité, pour les moyens qu'il propose.

| Id | Exigence | Niveau |
|---|---|---|
| IDN-AUT-01 | Le niveau faible (`eidas1`) exige au moins un facteur. | OBLIGATOIRE |
| IDN-AUT-02 | Le niveau substantiel (`eidas2`) exige deux facteurs de catégories différentes. | OBLIGATOIRE |
| IDN-AUT-03 | Le niveau élevé (`eidas3`) exige deux facteurs, dont un matériel ou biométrique résistant à l'hameçonnage. | OBLIGATOIRE |
| IDN-AUT-04 | Le fournisseur restitue les facteurs utilisés (`amr`) et la date de l'authentification (`auth_time`) ; TogoConnect vérifie leur cohérence avec le niveau déclaré. | OBLIGATOIRE |
| IDN-AUT-05 | Un code reçu par SMS ou USSD compte pour un facteur de possession. Seul, il ne dépasse pas le niveau faible. | OBLIGATOIRE |
| IDN-AUT-06 | Lorsqu'un code par SMS ou USSD sert de second facteur, le fournisseur contrôle qu'il n'y a pas eu de changement récent de carte SIM. | OBLIGATOIRE |
| IDN-AUT-07 | Un code à usage unique expire en [5] minutes, ne sert qu'une fois et n'apparaît dans aucun journal. | OBLIGATOIRE |
| IDN-AUT-08 | Un mot de passe compte au moins [15] caractères s'il est le seul facteur, et au moins [8] s'il est combiné à un second facteur, sans règle de composition imposée ; les mots de passe courants ou déjà compromis sont refusés. | OBLIGATOIRE |
| IDN-AUT-09 | Le renouvellement périodique du mot de passe n'est pas imposé ; il l'est en cas de compromission. | OBLIGATOIRE |
| IDN-AUT-10 | Les mots de passe et codes secrets sont conservés sous forme d'empreinte salée, par un algorithme conçu pour cet usage. | OBLIGATOIRE |
| IDN-AUT-11 | Les données biométriques sont comparées chez l'ANID ou sur l'appareil de l'usager ; elles ne sont transmises à aucun service. | OBLIGATOIRE |
| IDN-AUT-12 | Chaque fournisseur propose au moins un moyen résistant à l'hameçonnage. | RECOMMANDÉ |
| IDN-AUT-13 | Les agents publics et les administrateurs s'authentifient au moins au niveau substantiel, avec un moyen résistant à l'hameçonnage pour les administrateurs. | OBLIGATOIRE |

## 6.11 Sessions et élévation du niveau

| Id | Exigence | Niveau |
|---|---|---|
| IDN-SES-01 | Un service peut exiger un niveau supérieur en cours de session ; l'usager ne fournit alors que le facteur manquant. | OBLIGATOIRE |
| IDN-SES-02 | Un service peut exiger une authentification récente avant un acte sensible (`max_age`, `prompt=login`). | OBLIGATOIRE |
| IDN-SES-03 | La session TogoConnect expire après [30] minutes d'inactivité et [12] heures au plus ; ces durées sont réduites au niveau élevé. | OBLIGATOIRE |
| IDN-SES-04 | La déconnexion de TogoConnect ferme la session chez le fournisseur d'identité et la signale aux services ouverts. | OBLIGATOIRE |
| IDN-SES-05 | Les témoins de session sont réservés aux connexions chiffrées et inaccessibles aux scripts. | OBLIGATOIRE |
| IDN-SES-06 | Sur un poste partagé (guichet, point relais), aucune session ne survit à la fin de la démarche. | OBLIGATOIRE |

## 6.12 Lutte contre la fraude et récupération d'accès

| Id | Exigence | Niveau |
|---|---|---|
| IDN-FRA-01 | Les tentatives d'authentification sont limitées : délai croissant après [5] échecs, sans blocage définitif du compte. | OBLIGATOIRE |
| IDN-FRA-02 | L'usager est averti de toute connexion depuis un appareil inconnu et de tout changement de moyen d'authentification. | OBLIGATOIRE |
| IDN-FRA-03 | L'ajout ou le remplacement d'un moyen d'authentification exige une authentification au niveau de ce moyen. | OBLIGATOIRE |
| IDN-FRA-04 | La récupération d'accès n'est jamais plus faible que le niveau du compte ; au niveau élevé, elle se fait en présence d'un agent habilité. | OBLIGATOIRE |
| IDN-FRA-05 | L'usager peut consulter ses moyens d'authentification et en révoquer un à tout moment. | OBLIGATOIRE |
| IDN-FRA-06 | Le fournisseur signale à TogoConnect tout moyen compromis ; TogoConnect ferme les sessions ouvertes avec ce moyen. | OBLIGATOIRE |
| IDN-FRA-07 | Les signaux de risque (appareil, lieu, horaire inhabituels) peuvent déclencher la demande d'un facteur supplémentaire. | RECOMMANDÉ |
| IDN-FRA-08 | Les messages d'erreur ne révèlent pas si un identifiant existe. | OBLIGATOIRE |

## 6.13 Correspondance entre secteurs

Ce service s'adresse aux machines des briques et services autorisés. Aucun usager ni agent IA ne l'appelle directement.

| Id | Exigence | Niveau |
|---|---|---|
| IDN-COR-01 | TogoConnect offre un service qui traduit l'identifiant dérivé d'une personne d'un secteur vers un autre. | OBLIGATOIRE |
| IDN-COR-02 | Un service ne demande une correspondance que pour les couples de secteurs et les finalités inscrits dans sa convention ; toute autre demande est refusée. | OBLIGATOIRE |
| IDN-COR-03 | La réponse contient l'identifiant du secteur demandé et rien d'autre : ni NIU, ni attribut d'identité. | OBLIGATOIRE |
| IDN-COR-04 | Chaque demande est journalisée avec le service, les deux secteurs, la finalité et la référence de l'opération. | OBLIGATOIRE |
| IDN-COR-05 | Le service qui reçoit un identifiant d'un autre secteur l'utilise pour la seule opération en cours ; il ne constitue pas de table de correspondance. | OBLIGATOIRE |
| IDN-COR-06 | Le nombre d'identifiants par demande et par jour est plafonné à [plafond par convention] ; un dépassement est refusé et signalé à l'ATD. | OBLIGATOIRE |
| IDN-COR-07 | L'identifiant obtenu n'est jamais renvoyé au service d'origine. | OBLIGATOIRE |

## 6.14 Personnes morales

La brique authentifie des personnes physiques. Une entreprise ou une association agit toujours par une personne qui la représente.

| Id | Exigence | Niveau |
|---|---|---|
| IDN-MOR-01 | Une personne morale n'a pas de compte : une personne physique s'authentifie, puis agit pour elle en vertu d'un mandat. | OBLIGATOIRE |
| IDN-MOR-02 | Une personne morale est désignée par son identifiant au registre des entreprises, et non par un identifiant dérivé. | OBLIGATOIRE |
| IDN-MOR-03 | La qualité de représentant légal est vérifiée auprès du registre des entreprises, par le RSIA. Tant que ce registre n'est pas raccordé, un agent habilité la contrôle sur pièces. | OBLIGATOIRE |
| IDN-MOR-04 | Le représentant légal peut donner mandat à une autre personne, pour un objet et une durée limités ; celle-ci ne peut pas le transmettre. | OBLIGATOIRE |
| IDN-MOR-05 | Le jeton remis au service indique la personne qui agit, la personne morale représentée et la qualité de la personne (`tg_organisation`). | OBLIGATOIRE |
| IDN-MOR-06 | Un mandat de représentation cesse dès que le registre des entreprises signale la fin de la qualité de représentant légal ; les mandats que cette personne a donnés sont soumis à la confirmation du nouveau représentant. | OBLIGATOIRE |
