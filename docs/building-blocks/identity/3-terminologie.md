# 3. Terminologie

| Terme | Définition |
|---|---|
| **NIU** | Numéro d'identification unique attribué par l'ANID à toute personne de nationalité togolaise ou résidant au Togo |
| **e-ID** | Système national d'identification biométrique opéré par l'ANID |
| **TogoConnect** | Fédération d'identité de l'État, opérée par l'ATD, sur le modèle de FranceConnect. Désignée « GouvTG Connect » dans la documentation technique de l'ATD |
| **Facteur d'authentification** | Preuve apportée par la personne : ce qu'elle sait, ce qu'elle possède ou ce qu'elle est |
| **Authentification à deux facteurs** | Authentification qui combine deux facteurs de catégories différentes |
| **Élévation du niveau** | Demande d'un facteur supplémentaire en cours de session, avant un acte sensible |
| **Résistant à l'hameçonnage** | Se dit d'un moyen d'authentification qui ne peut pas être capté par un faux site : clé de sécurité, certificat, biométrie en présence |
| **Fournisseur d'identité (FI)** | Entité qui authentifie une personne et transmet son identité à TogoConnect |
| **FI fondationnel** | FI qui crée l'identité et en tient le registre de référence : l'ANID |
| **FI dérivé** | FI qui authentifie une personne dont l'identité a d'abord été vérifiée auprès du FI fondationnel |
| **FI externe** | FI destiné aux personnes sans NIU, fondé sur un document de voyage |
| **Fournisseur de service (FS)** | Service numérique qui délègue l'authentification à TogoConnect |
| **Identité pivot** | Jeu minimal d'attributs restitué à l'identique quel que soit le FI utilisé |
| **Identifiant dérivé** | Identifiant propre à un secteur, calculé par TogoConnect, qui remplace le NIU dans les échanges |
| **Secteur** | Regroupement de services (santé, justice, éducation…) au sein duquel une personne garde le même identifiant dérivé |
| **Correspondance entre secteurs** | Traduction, par TogoConnect, de l'identifiant dérivé d'une personne dans un secteur vers son identifiant dérivé dans un autre |
| **Personne morale** | Entreprise, association ou autre organisme immatriculé, représenté par une personne physique |
| **Niveau de garantie** | Degré de confiance dans l'authentification : faible, substantiel, élevé |
| **Mandat** | Autorisation donnée à une personne d'agir pour une autre, pour un objet et une durée déterminés |
| **Délégation** | Autorisation donnée à un agent logiciel d'agir pour une personne, pour une démarche et une durée déterminées |
| **Agent IA sans usager** | Agent IA qui exécute une tâche de son administration alors qu'aucun usager n'est connecté |
| **Jeton propre** | Jeton délivré à un agent IA sans usager, en son nom, pour une tâche déclarée |
| **mTLS** | Authentification mutuelle par certificats entre deux machines |
| **RSIA** | Réseau d'échange de données entre administrations, opéré par l'ATD |
| **OpenID Connect (OIDC)** | Protocole standard d'authentification déléguée |
