# 6. Exigences fonctionnelles

## 6.1 Teneur de registre

| Id | Exigence | Niveau |
|---|---|---|
| REG-TEN-01 | Chaque enregistrement porte un identifiant stable, jamais réattribué. | OBLIGATOIRE |
| REG-TEN-02 | Le registre expose par le RSIA une interface de vérification et une interface de lecture. | OBLIGATOIRE |
| REG-TEN-03 | La vérification répond par oui ou non, sans transmettre la donnée. | OBLIGATOIRE |
| REG-TEN-04 | Le registre utilise les référentiels communs pour les lieux et les organismes. | OBLIGATOIRE |
| REG-TEN-05 | Le registre publie un événement à chaque création, modification ou radiation. | RECOMMANDÉ |
| REG-TEN-06 | Un enregistrement n'est jamais supprimé : il est clos, avec sa date de fin. | OBLIGATOIRE |
| REG-TEN-07 | Chaque enregistrement porte un statut : `actif`, `suspendu`, `clos` ou `annule`. Un enregistrement annulé est réputé n'avoir jamais valu. | OBLIGATOIRE |

## 6.2 Consommateurs

| Id | Exigence | Niveau |
|---|---|---|
| REG-CON-01 | Une administration ne demande pas à l'usager une pièce qu'un registre de référence peut attester. | OBLIGATOIRE |
| REG-CON-02 | Un consommateur ne constitue pas de copie d'un registre de personnes, sauf base légale. | OBLIGATOIRE |
| REG-CON-03 | Un consommateur qui constate une erreur la signale au teneur, par une demande de rectification. | RECOMMANDÉ |

## 6.3 Personnes concernées

| Id | Exigence | Niveau |
|---|---|---|
| REG-PER-01 | Une personne consulte les données qui la concernent, après authentification au niveau substantiel. | OBLIGATOIRE |
| REG-PER-02 | Elle peut demander une rectification ; la demande est tracée et reçoit une réponse sous [délai]. | OBLIGATOIRE |
| REG-PER-03 | Elle consulte la liste des organismes qui ont interrogé ses données. | RECOMMANDÉ |
| REG-PER-04 | La liste indique l'organisme, la finalité, le niveau de réponse et la date. Seule une consultation qu'un texte soustrait à l'information de la personne n'y figure pas. | RECOMMANDÉ |

## 6.4 Référentiels communs

| Id | Exigence | Niveau |
|---|---|---|
| REG-REF-01 | Chaque code a une date de début et, s'il est retiré, une date de fin et un code de remplacement. | OBLIGATOIRE |
| REG-REF-02 | Les référentiels se téléchargent en entier et s'interrogent code par code. | OBLIGATOIRE |
| REG-REF-03 | Un référentiel géographique porte les contours des territoires. | RECOMMANDÉ |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| REG-AGT-01 | Un agent IA qui agit pour un usager lit un registre par un serveur MCP, avec le jeton délégué de l'usager, pour les seules données de cet usager. | OBLIGATOIRE |
| REG-AGT-02 | Un agent IA n'écrit pas dans un registre de référence. Il prépare une demande, que son auteur confirme et qu'un agent public valide. | OBLIGATOIRE |
| REG-AGT-03 | Un agent IA privilégie la vérification par oui ou non. | RECOMMANDÉ |
| REG-AGT-04 | Un agent IA lit les référentiels communs et la liste des registres avec son seul certificat, sans jeton d'usager. | OPTIONNEL |
| REG-AGT-05 | Un agent IA sans usager lit un registre avec son jeton propre, pour la tâche déclarée à son enregistrement (IDN-AGT-06) et si le droit d'accès de son administration l'autorise. | OBLIGATOIRE |
| REG-AGT-06 | Un agent IA sans usager désigne une personne par la référence déjà remise à son administration ; le registre ne demande pas de correspondance entre secteurs pour lui (IDN-AGT-09). | OBLIGATOIRE |
| REG-AGT-07 | Un agent IA ne reçoit une réponse au niveau `champs` que si le droit d'accès l'autorise expressément. | OBLIGATOIRE |
| REG-AGT-08 | Ne sont pas ouverts aux agents IA : la recherche d'une personne, le niveau `complet`, l'ouverture d'un droit d'accès et la délivrance d'une attestation. | OBLIGATOIRE |

## 6.6 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| REG-CTR-01 | Les référentiels communs se chargent sur un terminal pour un usage hors ligne. | OBLIGATOIRE |
| REG-CTR-02 | Aucun registre de personnes n'est copié en entier sur un terminal. | OBLIGATOIRE |
| REG-CTR-03 | Une saisie hors ligne (déclaration de naissance en zone isolée) porte l'empreinte de son contenu et l'identité de l'agent public authentifié sur le terminal. Au retour de la connexion, l'agent public la signe selon la brique Signature électronique, puis elle est contrôlée et intégrée. | RECOMMANDÉ |

## 6.7 Découverte des registres

| Id | Exigence | Niveau |
|---|---|---|
| REG-DCV-01 | Chaque registre de référence a une fiche publique : teneur, objet, champs, questions, niveaux de réponse, services exposés. | OBLIGATOIRE |
| REG-DCV-02 | La liste des registres se cherche par objet, teneur, secteur, champ ou mot-clé. | OBLIGATOIRE |
| REG-DCV-03 | Ni la liste ni les fiches ne contiennent d'enregistrement ou de valeur enregistrée. | OBLIGATOIRE |
| REG-DCV-04 | Chaque champ est décrit avec son type, sa classification selon la brique Catalogue des données et l'indication qu'il contient ou non une donnée personnelle. | OBLIGATOIRE |
| REG-DCV-05 | La brique Catalogue des données reprend automatiquement les fiches ; le teneur ne les saisit qu'une fois. | RECOMMANDÉ |

## 6.8 Réponses graduées

Les cinq niveaux sont présentés au chapitre 4.2.

| Id | Exigence | Niveau |
|---|---|---|
| REG-REP-01 | Un registre répond au niveau demandé et ne renvoie rien de plus. | OBLIGATOIRE |
| REG-REP-02 | Un consommateur demande le niveau le plus réduit qui suffit à sa finalité. | OBLIGATOIRE |
| REG-REP-03 | Un registre de personnes offre au moins les niveaux `existence` et `verification`. | OBLIGATOIRE |
| REG-REP-04 | Un registre publie, sous forme de questions calculées, les questions que les services lui posent le plus souvent. | RECOMMANDÉ |
| REG-REP-05 | La fiche de registre indique, pour chaque question calculée, son libellé et les champs utilisés. | OBLIGATOIRE |
| REG-REP-06 | Une donnée manquante donne la réponse `indetermine`, jamais `non`. | OBLIGATOIRE |
| REG-REP-07 | Au niveau `champs`, le registre transmet les champs demandés et autorisés. Une demande qui contient un champ non autorisé est refusée en entier. | OBLIGATOIRE |
| REG-REP-08 | Le niveau `complet` est réservé au teneur, à la personne concernée et aux services qu'un texte désigne ; ce texte est cité dans le droit d'accès. | OBLIGATOIRE |
| REG-REP-09 | Le nombre de vérifications portant sur une même personne est limité à [nombre] par jour et par consommateur, pour empêcher de deviner une valeur par essais successifs. | OBLIGATOIRE |
| REG-REP-10 | Lorsque le consommateur et le registre relèvent de deux secteurs, le registre obtient la correspondance auprès de la brique Identité (IDN 6.13) ; il ne renvoie pas l'identifiant de son propre secteur. | OBLIGATOIRE |
| REG-REP-11 | Un consommateur qui doit revenir sur un même enregistrement de personne reçoit une référence qui lui est propre. Deux consommateurs ne reçoivent pas la même. | OBLIGATOIRE |

## 6.9 Droits d'accès

La convention de partage de données (SOC-DON-04) fonde le droit d'accès, qui en est la traduction technique dans le registre.

| Id | Exigence | Niveau |
|---|---|---|
| REG-DRO-01 | Un service n'interroge un registre qu'au titre d'un droit d'accès ouvert par le teneur. Ce droit précise la finalité, les niveaux, les questions, les champs, le plafond et la durée. | OBLIGATOIRE |
| REG-DRO-02 | Le teneur n'ouvre le niveau `champs` que si le demandeur justifie qu'une vérification ou une question ne suffit pas. | OBLIGATOIRE |
| REG-DRO-03 | Chaque demande cite son droit d'accès et sa finalité ; une demande qui en sort est refusée et inscrite au journal. | OBLIGATOIRE |
| REG-DRO-04 | Un dépassement du plafond quotidien est refusé et signalé au teneur. | OBLIGATOIRE |
| REG-DRO-05 | Un droit d'accès a une date de fin ; il est réexaminé avant d'être renouvelé. | OBLIGATOIRE |
| REG-DRO-06 | La liste des droits ouverts sur un registre de personnes est consultable par l'IPDCP. | OBLIGATOIRE |
| REG-DRO-07 | Si le droit d'accès exige l'accord de la personne, la demande porte la référence de cet accord. | OBLIGATOIRE |
| REG-DRO-08 | Les référentiels communs et les champs classés `ouverte` se lisent sans droit d'accès. | RECOMMANDÉ |

## 6.10 Recherche d'une personne

Elle sert lorsque la personne ne connaît pas son identifiant, par exemple au guichet.

| Id | Exigence | Niveau |
|---|---|---|
| REG-RCH-01 | Un registre de personnes peut offrir une recherche à partir de critères déclarés : nom, prénoms, date et lieu de naissance. | OPTIONNEL |
| REG-RCH-02 | Un registre qui offre la recherche fixe les critères exigés, et refuse une demande incomplète. | OBLIGATOIRE |
| REG-RCH-03 | La réponse est `aucune`, `unique` ou `multiple`. Le registre ne renvoie jamais de liste de personnes ni leur nombre. | OBLIGATOIRE |
| REG-RCH-04 | Une réponse `unique` ne contient que la référence propre au consommateur. | OBLIGATOIRE |
| REG-RCH-05 | La recherche est effectuée par un agent public identifié, au titre d'un droit d'accès qui la prévoit. | OBLIGATOIRE |

## 6.11 Événements

| Id | Exigence | Niveau |
|---|---|---|
| REG-EVT-01 | Un événement porte une référence, un type et une date d'effet ; il ne contient aucune valeur de l'enregistrement. | OBLIGATOIRE |
| REG-EVT-02 | Un consommateur ne s'abonne qu'aux enregistrements pour lesquels il a un droit d'accès en cours. | OBLIGATOIRE |
| REG-EVT-03 | Un événement sans accusé de réception est présenté de nouveau pendant [7] jours, puis le teneur et l'abonné sont alertés. | RECOMMANDÉ |
| REG-EVT-04 | Le registre des entreprises signale à la brique Identité la fin de la qualité de représentant légal, dont dépendent les mandats (IDN-MOR-06). | OBLIGATOIRE |

## 6.12 Attestations vérifiables (facultatif)

Section facultative. Un registre qui ne délivre pas d'attestation est pleinement conforme à la brique. Les exigences REG-ATT-03 à REG-ATT-12 ne concernent que les registres et les services qui font ce choix.

| Id | Exigence | Niveau |
|---|---|---|
| REG-ATT-01 | Un registre peut délivrer à une personne une attestation vérifiable tirée de son enregistrement, que la personne conserve dans son portefeuille numérique et présente elle-même. | OPTIONNEL |
| REG-ATT-02 | Aucun service n'exige une attestation vérifiable comme seule preuve : la vérification auprès du registre et l'acte cacheté (SIG-CAC-03) restent admis. | OBLIGATOIRE |
| REG-ATT-03 | Un registre qui délivre des attestations suit la norme OpenID4VCI 1.0, au format SD-JWT VC. | RECOMMANDÉ |
| REG-ATT-04 | L'attestation ne porte que les champs et les réponses prévus dans la fiche de registre ; la personne choisit parmi eux ceux qu'elle montre. | RECOMMANDÉ |
| REG-ATT-05 | L'attestation est liée à une clé du portefeuille de la personne, pour qu'une copie soit inutilisable par un autre. | RECOMMANDÉ |
| REG-ATT-06 | L'attestation est délivrée après authentification de la personne par TogoConnect, au niveau substantiel. | RECOMMANDÉ |
| REG-ATT-07 | L'attestation porte le cachet du teneur ; la fiche de registre indique les types délivrés et l'adresse des clés publiques. | RECOMMANDÉ |
| REG-ATT-08 | Le teneur publie une liste d'états, sans donnée personnelle, qui indique si une attestation est toujours valable. La suspension, la clôture ou l'annulation de l'enregistrement y est reportée dans le délai annoncé par la fiche. | RECOMMANDÉ |
| REG-ATT-09 | Un service qui vérifie une attestation suit la norme OpenID4VP 1.0, ne demande que les données utiles et n'interroge pas le registre. | RECOMMANDÉ |
| REG-ATT-10 | L'émission et la vérification suivent le profil de sécurité HAIP 1.0. | OPTIONNEL |
| REG-ATT-11 | Une attestation est aussi offerte au format W3C Verifiable Credentials 2.0. | OPTIONNEL |
| REG-ATT-12 | Un terminal vérifie une attestation hors ligne à partir de clés et de listes d'états chargées à l'avance, et affiche la date de ces listes. | OPTIONNEL |
