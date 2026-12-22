# 9. Flux internes

## 9.1 Appel d'un service

1. Le système consommateur adresse sa demande à son serveur de sécurité.
2. Ce serveur signe la demande et l'envoie au serveur du fournisseur.
3. Le serveur du fournisseur vérifie le certificat, la signature et le droit d'accès, fondé sur une convention en vigueur. À défaut, il refuse.
4. Il transmet la demande au système fournisseur.
5. Si la demande vient d'un autre secteur et porte sur une personne, le fournisseur obtient de TogoConnect l'identifiant qui lui est propre.
6. La réponse suit le chemin inverse, signée par le fournisseur.
7. Les deux serveurs journalisent et horodatent l'échange.

## 9.2 Publication d'un service

1. Le fournisseur rédige la fiche de service et le fichier OpenAPI.
2. La cellule RSIA vérifie la fiche et la publie au catalogue.
3. Le service est ouvert en test, puis en production.
4. Chaque consommateur signe une convention ; le fournisseur ouvre son droit d'accès (9.3).

## 9.3 Demande d'accès entre deux administrations

1. L'OTR trouve au catalogue un service de la CNSS et lit ses conditions d'accès.
2. Il essaie le service dans l'environnement de test, sur des données fictives.
3. Il demande une convention : service, finalité, sous-système, durée, base légale.
4. La CNSS accepte, ou refuse en donnant ses raisons. En cas de désaccord, l'OTR saisit le comité de pilotage.
5. Les deux parties signent. Si la convention porte sur des données personnelles, elle est transmise à l'IPDCP.
6. La cellule RSIA inscrit la référence de la convention sur la liste.
7. La CNSS ouvre le droit d'accès du sous-système désigné, jusqu'à la date de fin.

## 9.4 Événement transmis aux abonnés

1. Une administration s'abonne auprès du fournisseur, pour des références qu'elle connaît et au titre de son droit d'accès.
2. Un changement est enregistré, par exemple un décès à l'état civil.
3. Le fournisseur appelle chaque abonné concerné par le RSIA, avec la référence propre à cet abonné.
4. L'abonné enregistre l'événement, puis répond `204`.
5. Sans réponse, le fournisseur recommence pendant [7] jours, puis alerte.
6. L'abonné interroge le service pour connaître le détail auquel il a droit.
7. Il applique ses propres règles ; un agent public prend toute décision qui touche aux droits de la personne.

## 9.5 Rattrapage après une coupure

1. Le serveur d'un abonné a été coupé pendant plusieurs jours.
2. À son retour, l'abonné demande les événements envoyés depuis le dernier qu'il a enregistré.
3. Le fournisseur renvoie la liste, dans la limite de [30] jours.
4. L'abonné écarte ceux qu'il connaît déjà et traite les autres.
5. Si la coupure a duré plus de [30] jours, il interroge le service pour chacune de ses références.
