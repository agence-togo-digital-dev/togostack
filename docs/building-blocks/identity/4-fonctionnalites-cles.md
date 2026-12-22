# 4. Fonctionnalités clés

## 4.1 Connexion unique

Un service se raccorde une fois à TogoConnect et accepte ensuite tous les fournisseurs d'identité admis. L'usager ne crée aucun compte dans le service.

## 4.2 Fédération ouverte de fournisseurs d'identité

| Type | Exemple | Public |
|---|---|---|
| Fondationnel | e-ID de l'ANID | Personnes détentrices d'un NIU |
| Dérivé | [opérateurs mobiles, banques, fournisseur dédié aux agents publics] | Personnes détentrices d'un NIU |
| Externe | [fournisseur fondé sur le passeport] | Étrangers non-résidents, par exemple pour la demande de visa |

Un nouveau fournisseur s'ajoute sans modification des services raccordés.

## 4.3 Identité pivot

Quel que soit le fournisseur choisi par l'usager, le service reçoit les mêmes attributs, issus du registre de l'ANID lorsque la personne détient un NIU.

## 4.4 Niveaux de garantie

Chaque service déclare le niveau qu'il exige. TogoConnect ne propose à l'usager que les fournisseurs capables de l'atteindre.

Les trois niveaux sont ceux que TogoConnect utilise déjà. La brique les définit par le nombre et la nature des facteurs d'authentification.

| Niveau | Valeur | Facteurs exigés | Moyens types | Usages types |
|---|---|---|---|---|
| **Faible** | `eidas1` | Un facteur | Mot de passe ; ou NIU et code à usage unique par SMS ou USSD | Consultation, prise de rendez-vous |
| **Substantiel** | `eidas2` | Deux facteurs de catégories différentes | Mot de passe et code à usage unique ; application mobile déverrouillée par code ou empreinte ; carte e-ID et code | Dépôt d'une demande, accès à un dossier personnel |
| **Élevé** | `eidas3` | Deux facteurs, dont un matériel ou biométrique résistant à l'hameçonnage | Biométrie devant un agent habilité ; certificat sur support matériel ; clé de sécurité | Actes à fort enjeu juridique ou financier |

Les trois catégories de facteurs sont : ce que la personne sait (mot de passe, code secret), ce qu'elle possède (téléphone, carte, clé) et ce qu'elle est (empreinte, visage). Le NIU est un identifiant, pas un facteur.

Un service peut demander une élévation du niveau en cours de session : l'usager connecté au niveau faible ne fournit le second facteur qu'au moment de l'acte qui l'exige.

## 4.5 Canaux adaptés au contexte togolais

* **Téléphone simple :** authentification par USSD ou SMS, sans données mobiles.
* **Guichet et point relais :** authentification assistée par un agent habilité.
* **Hors ligne :** vérification locale du QR code de la carte e-ID, avec synchronisation différée.

## 4.6 Mandat et mode assisté

Une personne peut agir pour une autre : un parent pour son enfant, un proche pour une personne qui ne lit pas, un agent de guichet pour un usager. Le mandat précise qui agit, pour qui, pour quel objet et jusqu'à quand.

Une personne peut aussi agir pour une personne morale. Par exemple, la gérante d'une entreprise de Kara se connecte avec sa propre identité, puis choisit d'agir pour son entreprise. Elle peut confier une démarche à son comptable, pour un objet et une durée limités.

## 4.7 Délégation aux agents IA

Un agent logiciel agit avec un jeton délégué par l'usager, limité à une démarche et à une durée. Chaque agent et chaque serveur MCP porte son propre certificat.

Certains agents IA travaillent sans qu'un usager soit connecté. Par exemple, la nuit, un agent IA repère les dossiers incomplets d'un ministère. Il agit alors en son propre nom, avec des droits limités à cette tâche, sous la responsabilité de son administration.

## 4.8 Consentement et traçabilité

L'usager voit quelles données sont transmises à quel service et peut consulter l'historique de ses connexions.

## 4.9 Protection du NIU

Les services reçoivent un identifiant dérivé par secteur : une personne garde le même identifiant dans tous les services d'un secteur, et en change d'un secteur à l'autre. Les rapprochements restent simples à l'intérieur d'un secteur, par exemple dans l'espace santé, et impossibles entre secteurs sans passer par TogoConnect. Le NIU n'est transmis qu'aux services qui disposent d'une base légale et d'une convention.

## 4.10 Correspondance entre secteurs

Certaines briques, comme Notification et Paiement, servent tous les secteurs. Elles demandent à TogoConnect de traduire l'identifiant reçu d'un secteur vers le leur, sans jamais recevoir le NIU.

Par exemple, un hôpital demande d'envoyer un rappel à la patiente qu'il connaît sous l'identifiant `A12`. Notification fait traduire `A12` en `N58`, son propre identifiant pour cette personne, et retrouve ainsi ses préférences de contact. L'hôpital ne voit pas `N58`, et chaque traduction laisse une trace.
