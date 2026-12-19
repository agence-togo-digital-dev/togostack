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

| Niveau | Moyens types | Usages types |
|---|---|---|
| **Faible** | NIU et code à usage unique par SMS ou USSD | Consultation, prise de rendez-vous |
| **Substantiel** | Application mobile, carte e-ID vérifiée | Dépôt d'une demande, accès à un dossier personnel |
| **Élevé** | Biométrie devant un agent habilité, certificat | Actes à fort enjeu juridique ou financier |

## 4.5 Canaux adaptés au contexte togolais

* **Téléphone simple :** authentification par USSD ou SMS, sans données mobiles.
* **Guichet et point relais :** authentification assistée par un agent habilité.
* **Hors ligne :** vérification locale du QR code de la carte e-ID, avec synchronisation différée.

## 4.6 Mandat et mode assisté

Une personne peut agir pour une autre : un parent pour son enfant, un proche pour une personne qui ne lit pas, un agent de guichet pour un usager. Le mandat précise qui agit, pour qui, pour quel objet et jusqu'à quand.

## 4.7 Délégation aux agents IA

Un agent logiciel agit avec un jeton délégué par l'usager, limité à une démarche et à une durée. Chaque agent et chaque serveur MCP porte son propre certificat.

## 4.8 Consentement et traçabilité

L'usager voit quelles données sont transmises à quel service et peut consulter l'historique de ses connexions.

## 4.9 Protection du NIU

Les services reçoivent un identifiant dérivé par secteur : une personne garde le même identifiant dans tous les services d'un secteur, et en change d'un secteur à l'autre. Les rapprochements restent simples à l'intérieur d'un secteur, par exemple dans l'espace santé, et impossibles entre secteurs sans passer par TogoConnect. Le NIU n'est transmis qu'aux services qui disposent d'une base légale et d'une convention.
