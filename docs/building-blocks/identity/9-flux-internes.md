# 9. Flux internes

## 9.1 Connexion en ligne

1. L'usager clique sur « Se connecter avec TogoConnect » dans le service.
2. Le service redirige vers TogoConnect en indiquant le niveau de garantie exigé.
3. TogoConnect affiche les fournisseurs d'identité admis pour ce niveau.
4. L'usager choisit son fournisseur et s'y authentifie.
5. Le fournisseur renvoie à TogoConnect l'identité pivot, le NIU chiffré et le niveau atteint.
6. TogoConnect contrôle le niveau, calcule l'identifiant dérivé et, à la première connexion, recueille le consentement.
7. TogoConnect remet les jetons au service, liés à son certificat.
8. Le service ouvre la session et journalise.

## 9.2 Connexion par téléphone simple

1. L'usager compose le code USSD du service ou appelle un point relais.
2. Il saisit son NIU.
3. Le fournisseur d'identité envoie un code à usage unique au numéro rattaché au NIU.
4. L'usager saisit le code.
5. Le fournisseur atteste l'authentification au niveau faible.
6. La suite est identique au flux 9.1, à partir de l'étape 5.

## 9.3 Démarche assistée au guichet

1. L'agent se connecte avec son identité professionnelle.
2. Il identifie l'usager : carte e-ID et QR code, ou biométrie selon le niveau exigé.
3. L'usager donne son accord, qui est tracé.
4. TogoConnect remet au service un jeton qui désigne l'usager (`sub`) et l'agent (`act`).
5. Le service journalise les deux identités.

## 9.4 Inscription auprès d'un fournisseur dérivé

1. La personne demande un moyen d'authentification auprès du fournisseur.
2. Le fournisseur vérifie son identité auprès de l'ANID : authentification e-ID, ou service `verify` par le RSIA.
3. Le fournisseur rattache le moyen d'authentification au NIU.
4. Il enregistre le niveau de la vérification initiale, qui plafonne le niveau qu'il pourra déclarer.

## 9.5 Délégation à un agent IA

1. L'usager, connecté, demande à un agent de réaliser une démarche.
2. L'agent présente son certificat et demande un jeton délégué pour cette démarche.
3. TogoConnect vérifie l'enregistrement de l'agent, le périmètre demandé et le niveau de la session.
4. TogoConnect délivre un jeton court, lié au certificat de l'agent.
5. L'agent appelle le service. Pour un acte de niveau élevé, le service demande une confirmation à l'usager.
6. Le service journalise l'usager et l'agent.

## 9.6 Vérification hors ligne

1. Le terminal habilité lit le QR code de la carte e-ID.
2. Il en contrôle la signature avec les clés publiques chargées à l'avance.
3. Il enregistre la vérification localement.
4. Au retour de la connexion, il synchronise ses journaux et met à jour ses clés et ses listes de révocation.

## 9.7 Suspension d'un fournisseur ou d'un service

1. L'ATD constate un incident ou reçoit un signalement.
2. Elle passe le statut à `suspendu` et demande à la CDA la révocation du certificat.
3. TogoConnect retire le fournisseur de l'écran de choix, ou refuse les demandes du service.
4. L'incident est traité selon la procédure de gestion des incidents du RSIA (document 7).

## 9.8 Élévation du niveau en cours de session

1. L'usager, connecté au niveau faible, demande un acte qui exige le niveau substantiel.
2. Le service renvoie vers TogoConnect en indiquant le niveau exigé.
3. TogoConnect constate que la session est au niveau faible et renvoie vers le fournisseur d'identité.
4. Le fournisseur ne demande que le second facteur.
5. Le fournisseur atteste le nouveau niveau, les facteurs utilisés et la date.
6. TogoConnect remet au service un nouveau jeton au niveau substantiel.

## 9.9 Récupération d'accès

1. L'usager déclare avoir perdu son moyen d'authentification.
2. Le fournisseur d'identité révoque ce moyen et ferme les sessions ouvertes.
3. Au niveau faible ou substantiel, l'usager prouve son identité par un autre moyen de niveau au moins égal.
4. Au niveau élevé, ou à défaut d'autre moyen, l'usager se présente à un guichet avec sa carte e-ID.
5. Un nouveau moyen est délivré ; l'usager en est averti sur ses autres canaux.

## 9.10 Correspondance entre secteurs

1. Le service d'un hôpital demande à Notification d'envoyer un rappel à une patiente, désignée par son identifiant du secteur santé.
2. Notification présente cet identifiant à TogoConnect, avec la finalité et la référence du message.
3. TogoConnect vérifie le certificat de Notification, puis sa convention : secteurs, finalité, plafond.
4. TogoConnect remet l'identifiant de la patiente dans le secteur de Notification et inscrit la demande au journal.
5. Notification retrouve les préférences de contact et envoie le message.
6. Notification rend compte à l'hôpital avec la référence du message, sans lui transmettre l'identifiant obtenu.

Si la convention ne couvre pas la demande, TogoConnect répond `tg_correspondance_non_autorisee` et journalise le refus ; le message n'est pas envoyé et l'hôpital en est informé.

## 9.11 Tâche d'un agent IA sans usager

1. L'administration enregistre l'agent IA auprès de TogoConnect avec sa tâche, les données accessibles et son superviseur.
2. À l'heure prévue, l'agent IA présente son certificat et demande un jeton propre pour cette tâche.
3. TogoConnect vérifie que l'agent IA est en production et que la tâche est déclarée.
4. TogoConnect délivre un jeton court, lié au certificat, et journalise la délivrance.
5. L'agent IA lit les dossiers que sa tâche autorise et dresse la liste des dossiers incomplets.
6. Au matin, un agent public examine la liste et décide des suites.

Si l'agent IA est suspendu, TogoConnect ne délivre plus de jeton ; les jetons déjà délivrés cessent de valoir au plus tard à leur expiration.

## 9.12 Démarche pour une personne morale

1. La personne se connecte avec sa propre identité et demande à agir pour une entreprise.
2. TogoConnect cherche un mandat en cours ; à défaut, il interroge le registre des entreprises par le RSIA.
3. Le registre confirme ou non la qualité de représentant légal.
4. TogoConnect remet au service un jeton qui désigne la personne (`sub`) et l'entreprise (`tg_organisation`).
5. Le service vérifie que le mandat couvre la démarche, puis journalise la personne et l'entreprise.
