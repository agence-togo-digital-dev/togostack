# 6. Exigences fonctionnelles

## 6.1 Membres

| Id | Exigence | Niveau |
|---|---|---|
| ECH-MBR-01 | Un organisme n'échange qu'après signature de la charte et de la convention d'adhésion. | OBLIGATOIRE |
| ECH-MBR-02 | Chaque membre désigne un référent administratif, technique et sécurité. | OBLIGATOIRE |
| ECH-MBR-03 | Le serveur de sécurité respecte la politique de sécurité du RSIA. | OBLIGATOIRE |

## 6.2 Services

| Id | Exigence | Niveau |
|---|---|---|
| ECH-SRV-01 | Tout service est décrit par une fiche de service et un fichier OpenAPI avant sa publication. | OBLIGATOIRE |
| ECH-SRV-02 | Les services nouveaux sont en REST et JSON. | OBLIGATOIRE |
| ECH-SRV-03 | Un service qui porte sur une personne la désigne par un identifiant dérivé ou par une référence propre au consommateur. Le NIU n'est admis que dans les conditions de la brique Identité (IDN-EXT-13). | OBLIGATOIRE |
| ECH-SRV-04 | Le fournisseur propose, quand la question s'y prête, une réponse par oui ou non. | RECOMMANDÉ |
| ECH-SRV-05 | Le retrait d'une version suit le préavis du socle (SOC-STD-05). | OBLIGATOIRE |
| ECH-SRV-06 | La fiche de service déclare une disponibilité cible. Si une autre brique dépend du service, cette cible est au moins égale à la sienne. | OBLIGATOIRE |

## 6.3 Accès

Aucun service n'est ouvert à tous les membres. Le droit d'accès est la traduction technique d'une convention.

| Id | Exigence | Niveau |
|---|---|---|
| ECH-ACC-01 | L'accès au service d'un autre membre exige toujours une convention de partage signée, que les données soient personnelles ou non. Il est ouvert par sous-système consommateur. | OBLIGATOIRE |
| ECH-ACC-02 | Une convention qui porte sur des données personnelles est transmise à l'IPDCP. | OBLIGATOIRE |
| ECH-ACC-03 | Le fournisseur peut couper l'accès d'un consommateur sans délai en cas d'usage hors finalité. | OBLIGATOIRE |
| ECH-ACC-04 | La convention précise les services, les sous-systèmes consommateurs, la finalité, les opérations, la durée et, s'il y a lieu, la base légale, les événements et l'usage par des agents IA. | OBLIGATOIRE |
| ECH-ACC-05 | Une même convention peut couvrir plusieurs services entre les deux mêmes membres ; en ajouter un se fait par avenant. | RECOMMANDÉ |
| ECH-ACC-06 | Le droit d'accès cite sa convention, ne va pas au-delà et prend fin au plus tard avec elle. La suspension ou la résiliation de la convention le coupe. | OBLIGATOIRE |
| ECH-ACC-07 | Le fournisseur répond à une demande de convention sous [15] jours ouvrés. Un refus est motivé ; le demandeur peut saisir le comité de pilotage. | RECOMMANDÉ |
| ECH-ACC-08 | La cellule RSIA tient la liste des conventions : parties, services, dates et empreinte du texte signé. L'IPDCP peut la consulter. | OBLIGATOIRE |
| ECH-ACC-09 | Un accès ouvert avant la présente fiche sans convention est régularisé avant le [date] ; à défaut, il est fermé. | OBLIGATOIRE |

## 6.4 Acteurs privés

| Id | Exigence | Niveau |
|---|---|---|
| ECH-PRV-01 | Un acteur privé se raccorde par un réseau privé (VPN ou SD-WAN), avec TLS authentifié côté serveur et côté client. | OBLIGATOIRE |
| ECH-PRV-02 | Son admission exige un agrément sectoriel, un audit et l'avis de l'ANCy et de l'IPDCP. | OBLIGATOIRE |
| ECH-PRV-03 | Un acteur privé n'accède qu'aux services ouverts à son cercle. | OBLIGATOIRE |

## 6.5 Événements

| Id | Exigence | Niveau |
|---|---|---|
| ECH-EVT-01 | Un fournisseur peut publier des événements ; l'abonnement suit les mêmes règles d'accès qu'un service. | RECOMMANDÉ |
| ECH-EVT-02 | Un événement porte la référence de l'objet concerné, un type et des dates, sans aucune autre donnée ; le détail est lu par un appel de service. | OBLIGATOIRE |
| ECH-EVT-03 | La fiche de service liste les types d'événements publiés. | OBLIGATOIRE |
| ECH-EVT-04 | Un abonnement cite un droit d'accès en cours et se limite aux types d'événements que ce droit autorise. | OBLIGATOIRE |
| ECH-EVT-05 | L'abonné indique les références qu'il connaît déjà. Un abonnement à tous les objets, par exemple à toutes les naissances, n'est possible que si la convention le prévoit. | OBLIGATOIRE |
| ECH-EVT-06 | Pour une personne, la référence est propre à chaque abonné : deux abonnés ne peuvent pas rapprocher leurs événements. | OBLIGATOIRE |
| ECH-EVT-07 | Le fournisseur envoie l'événement directement à chaque abonné, par le RSIA. Aucun composant central ne le reçoit, et aucun abonné ne connaît les autres. | OBLIGATOIRE |
| ECH-EVT-08 | L'abonné accuse réception après avoir enregistré l'événement. | OBLIGATOIRE |
| ECH-EVT-09 | Sans accusé de réception, l'événement est présenté de nouveau, à intervalles croissants, pendant [7] jours ; le fournisseur et l'abonné sont ensuite alertés. | RECOMMANDÉ |
| ECH-EVT-10 | Le fournisseur garde la liste des événements envoyés pendant [30] jours, pour qu'un abonné puisse rattraper ceux qu'il a manqués. | RECOMMANDÉ |
| ECH-EVT-11 | L'abonné ignore un événement déjà reçu, reconnu à son identifiant, et ne suppose pas que les événements arrivent dans l'ordre. | OBLIGATOIRE |
| ECH-EVT-12 | Un événement ne suffit pas à décider : l'abonné interroge la source avant d'agir sur un dossier. | OBLIGATOIRE |
| ECH-EVT-13 | Un événement envoyé à tort est suivi d'un nouvel événement sur la même référence, qui conduit l'abonné à relire la source. | OBLIGATOIRE |
| ECH-EVT-14 | L'abonnement prend fin avec le droit d'accès, ou dès que l'abonné le demande. | OBLIGATOIRE |

Les registres appliquent en plus les règles de leur fiche (REG-EVT).

## 6.6 Usage par les agents IA

Un agent IA n'appelle jamais directement le RSIA : il passe par un serveur MCP, lui-même déclaré comme sous-système d'un membre.

| Id | Exigence | Niveau |
|---|---|---|
| ECH-AGT-01 | Un serveur MCP qui appelle le RSIA est un sous-système déclaré, soumis aux mêmes conventions. | OBLIGATOIRE |
| ECH-AGT-02 | Un agent IA n'obtient jamais plus de droits que le sous-système par lequel il passe. | OBLIGATOIRE |
| ECH-AGT-03 | L'appel porte le jeton délégué de l'usager ou, pour un agent IA sans usager, son jeton propre limité à la tâche déclarée (IDN-AGT-06). Le fournisseur vérifie ce jeton. | OBLIGATOIRE |
| ECH-AGT-04 | Le catalogue des services est lisible par machine, pour la génération des outils MCP. | RECOMMANDÉ |
| ECH-AGT-05 | Un accès n'est ouvert aux agents IA que si la convention le dit expressément. | OBLIGATOIRE |
| ECH-AGT-06 | Un agent IA ne signe pas de convention, n'ouvre pas de droit d'accès et ne crée pas d'abonnement ; il peut en préparer la demande. | OBLIGATOIRE |

## 6.7 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| ECH-CTR-01 | Un consommateur sur liaison instable place ses demandes en file d'attente et les rejoue sans doublon. | RECOMMANDÉ |
| ECH-CTR-02 | Chaque demande porte un identifiant unique qui permet au fournisseur d'ignorer un rejeu. | OBLIGATOIRE |
| ECH-CTR-03 | Au retour de la connexion, un abonné demande la liste des événements qu'il a manqués. | RECOMMANDÉ |

Hors ligne : sans objet. Un échange suppose deux parties joignables ; les besoins hors ligne sont couverts par les copies locales prévues dans les fiches Registres et Identité.

## 6.8 Lien avec la brique Identité

Le RSIA identifie des machines ; TogoConnect identifie des personnes. Le RSIA transporte les identifiants et les jetons, sans les traduire ni les conserver dans ses composants centraux.

| Id | Exigence | Niveau |
|---|---|---|
| ECH-IDN-01 | Une demande qui porte sur une personne indique son identifiant dérivé et le secteur auquel il appartient, ou une référence déjà remise par le fournisseur. | OBLIGATOIRE |
| ECH-IDN-02 | Si le consommateur et le fournisseur relèvent de deux secteurs, le fournisseur fait traduire l'identifiant par TogoConnect (IDN 6.13). Il ne renvoie pas l'identifiant de son propre secteur (IDN-COR-07). | OBLIGATOIRE |
| ECH-IDN-03 | La convention indique les secteurs des deux parties, pour que la correspondance soit autorisée ou écartée d'avance. | OBLIGATOIRE |
| ECH-IDN-04 | Le fournisseur qui reçoit un jeton vérifie sa signature, sa date de fin et sa portée, et contrôle qu'il a été délivré au sous-système qui appelle. | OBLIGATOIRE |
| ECH-IDN-05 | Un sous-système qui transmet des jetons est enregistré auprès de TogoConnect sous le même identifiant que sur le RSIA. | OBLIGATOIRE |
| ECH-IDN-06 | L'en-tête `X-Road-UserId` désigne l'agent public ou l'agent IA à l'origine de la demande ; il ne contient jamais de NIU. | OBLIGATOIRE |
| ECH-IDN-07 | Si TogoConnect est indisponible, les échanges à l'intérieur d'un secteur et ceux qui ne concernent pas une personne continuent ; les autres attendent (ECH-CTR-01). | RECOMMANDÉ |
