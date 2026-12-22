# 9. Flux internes

## 9.1 Vérification au cours d'une démarche

1. L'usager dépose une demande.
2. Le service pose une question au registre, par le RSIA, au niveau le plus réduit qui suffit.
3. Le registre contrôle le droit d'accès : finalité, niveau, plafond.
4. Si le service relève d'un autre secteur, le registre obtient l'identifiant de la personne auprès de TogoConnect.
5. Il répond oui ou non, sans transmettre la donnée.
6. Il inscrit la consultation à son journal ; la personne peut la voir.
7. Le service poursuit sans demander de pièce.

## 9.2 Rectification

1. La personne constate une erreur et dépose une demande.
2. Le teneur instruit, pièces à l'appui.
3. Il corrige l'enregistrement ; l'ancienne valeur reste à l'historique.
4. Un événement prévient les administrations abonnées, sans contenir la nouvelle valeur.
5. La personne reçoit une réponse motivée.

## 9.3 Mise à jour d'un référentiel

1. Le teneur prépare une nouvelle version, avec sa date d'effet.
2. Elle est annoncée [30] jours à l'avance.
3. À la date d'effet, les codes retirés renvoient à leur remplaçant.

## 9.4 Trouver un registre et obtenir un droit d'accès

1. Le service cherche, dans la liste des registres, celui qui fait foi pour la donnée utile.
2. Il lit la fiche et choisit le niveau le plus réduit qui suffit.
3. Il dépose auprès du teneur une demande qui indique sa finalité, le niveau et les questions souhaités.
4. Le teneur vérifie qu'un niveau plus réduit ne suffit pas.
5. Les deux parties signent la convention, transmise à l'IPDCP si elle porte sur des données personnelles.
6. Le teneur ouvre le droit d'accès, en test puis en production.

## 9.5 Recherche d'une personne au guichet

1. L'agent public saisit le nom, les prénoms et la date de naissance déclarés.
2. Le registre répond `multiple`, sans montrer aucun nom.
3. L'agent public ajoute le lieu de naissance.
4. Le registre répond `unique` et remet une référence propre au service.
5. La consultation est inscrite au journal, avec l'agent public qui l'a faite.

## 9.6 Événement transmis aux abonnés

1. L'officier d'état civil enregistre un décès ; l'enregistrement est clos.
2. Le registre envoie à chaque abonné un événement `cloture`, avec la référence propre à cet abonné.
3. L'abonné accuse réception, puis interroge le registre au niveau que son droit d'accès lui ouvre.
4. Il applique ses propres règles, par exemple l'arrêt d'une pension, décidé par un agent public.

## 9.7 Contrôle par un agent IA sans usager

1. L'administration responsable déclare la tâche de l'agent IA auprès de la brique Identité.
2. L'agent IA obtient un jeton propre, limité à cette tâche.
3. Il interroge le registre avec les références déjà remises à son administration, au niveau `question`.
4. Le registre inscrit la consultation avec l'agent IA et sa tâche.
5. L'agent IA signale les cas à examiner ; un agent public décide.

## 9.8 Saisie hors ligne

1. L'agent public s'authentifie sur le terminal et saisit la déclaration.
2. Le terminal calcule l'empreinte de la saisie, y joint l'identité de l'agent public et la met en attente.
3. Au retour de la connexion, l'agent public vérifie l'empreinte et signe la saisie.
4. Le registre contrôle les doublons et les codes utilisés.
5. L'enregistrement est créé, ou la saisie est renvoyée à l'agent public avec le motif.

## 9.9 Délivrance d'une attestation (facultatif)

1. La personne se connecte par TogoConnect et demande son attestation, par exemple de diplôme.
2. Le registre vérifie que l'enregistrement est actif et remet l'attestation au portefeuille de la personne.
3. La personne la présente à un employeur et choisit les données qu'elle montre.
4. L'employeur contrôle le cachet et la liste d'états, sans interroger le registre.

Une personne sans portefeuille demande un acte cacheté, avec son code de vérification imprimé.
