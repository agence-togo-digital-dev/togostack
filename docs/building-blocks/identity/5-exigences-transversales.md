# 5. Exigences transversales

## 5.1 Exigences du socle commun applicables

Les exigences du socle commun s'appliquent à la brique sans être répétées ici.

| Domaine du socle | Applicable | Précision pour la brique Identité |
|---|---|---|
| Sécurité des échanges (SOC-SEC) | Oui | Concerne les liaisons service–TogoConnect et TogoConnect–fournisseur d'identité |
| Authentification des usagers (SOC-AUT) | Oui | La brique est celle qui met en œuvre ces exigences |
| Protection des données (SOC-DON) | Oui | La brique produit l'identifiant dérivé visé par SOC-DON-03 |
| Journalisation (SOC-JRN) | Oui | |
| Disponibilité et exploitation (SOC-DSP) | Oui | |
| Inclusion (SOC-INC) | Oui | |
| Standards et interfaces (SOC-STD) | Oui | |
| Convention de nommage (SOC-NOM) | Oui | |
| Usage par les agents IA (SOC-IA) | Oui | Voir 6.8 ; la brique délivre les jetons délégués visés par SOC-IA-02 et les jetons propres des agents IA sans usager |
| Mode contraint (SOC-CTR) | Oui | Voir 6.9 |

Le mTLS authentifie les machines. Il ne remplace pas l'authentification de l'usager, qui relève d'OpenID Connect.

## 5.2 Exigences propres à la brique

### Jetons

| Id | Exigence | Niveau |
|---|---|---|
| IDN-EXT-01 | Les jetons d'accès sont liés au certificat du client (RFC 8705) : un jeton n'est utilisable que par la machine à laquelle il a été délivré. | OBLIGATOIRE |
| IDN-EXT-02 | Les jetons d'identité sont signés par un algorithme asymétrique (RS256, PS256 ou ES256) ; la signature par secret partagé (HS256) est interdite. Ils sont chiffrés lorsqu'ils contiennent le NIU. | OBLIGATOIRE |
| IDN-EXT-03 | Le protocole est OpenID Connect Core 1.0, flux par code d'autorisation avec PKCE (méthode `S256`). | OBLIGATOIRE |
| IDN-EXT-04 | Les flux implicite et par mot de passe sont interdits. | OBLIGATOIRE |
| IDN-EXT-05 | Les machines s'authentifient par certificat (`tls_client_auth`) ou par clé privée (`private_key_jwt`). Le secret partagé (`client_secret`) n'est admis pour aucun raccordement (SOC-SEC-05) ; les raccordements existants migrent selon IDN-TRA-04. | OBLIGATOIRE |
| IDN-EXT-06 | Les adresses de retour sont comparées à l'identique avec celles enregistrées ; les paramètres `state` et `nonce` sont obligatoires et vérifiés. | OBLIGATOIRE |
| IDN-EXT-07 | TogoConnect et chaque fournisseur d'identité publient un document de découverte et leurs clés publiques ; les clés de signature sont renouvelées au moins [une fois par an]. | OBLIGATOIRE |
| IDN-EXT-08 | Le code d'autorisation est à usage unique et expire en [60] secondes ; le jeton d'accès expire en [10] minutes au plus. | OBLIGATOIRE |
| IDN-EXT-09 | Aucun jeton de rafraîchissement n'est émis vers les services, sauf besoin justifié ; il est alors à usage unique et lié au certificat. | OBLIGATOIRE |

### Identifiants et données d'identité

| Id | Exigence | Niveau |
|---|---|---|
| IDN-EXT-10 | Chaque service reçoit un identifiant dérivé par secteur : identique pour tous les services d'un même secteur, différent d'un secteur à l'autre. | OBLIGATOIRE |
| IDN-EXT-11 | Chaque service est rattaché à un seul secteur de la nomenclature tenue par l'ATD. Une brique qui sert tous les secteurs forme un secteur à elle seule. | OBLIGATOIRE |
| IDN-EXT-12 | Le rapprochement d'identifiants entre deux secteurs passe par le service de correspondance de TogoConnect (6.13), sous convention transmise à l'IPDCP. | OBLIGATOIRE |
| IDN-EXT-13 | Le NIU n'est transmis qu'à un service disposant d'une base légale et d'une convention transmise à l'IPDCP. | OBLIGATOIRE |
| IDN-EXT-14 | Aucune donnée biométrique ne transite par TogoConnect. | OBLIGATOIRE |
| IDN-EXT-15 | TogoConnect ne conserve pas les attributs d'identité au-delà de la session. | OBLIGATOIRE |
| IDN-EXT-16 | Le consentement de l'usager est recueilli avant la première transmission à un service, et tracé. | OBLIGATOIRE |

### Journalisation

| Id | Exigence | Niveau |
|---|---|---|
| IDN-EXT-20 | Chaque authentification est journalisée avec le service, le fournisseur d'identité, le niveau de garantie et le résultat. | OBLIGATOIRE |
| IDN-EXT-21 | Toute action sous mandat journalise aussi le mandataire et, s'il y a lieu, la personne morale représentée. | OBLIGATOIRE |
| IDN-EXT-22 | L'usager peut consulter l'historique de ses connexions et des correspondances demandées sur son identifiant. | RECOMMANDÉ |

### Disponibilité

| Id | Exigence | Niveau |
|---|---|---|
| IDN-EXT-30 | Disponibilité cible de TogoConnect : [99,9 %]. | OBLIGATOIRE |
| IDN-EXT-31 | Chaque fournisseur d'identité s'engage sur une disponibilité chiffrée dans sa convention. | OBLIGATOIRE |
| IDN-EXT-32 | L'indisponibilité d'un fournisseur d'identité n'empêche pas la connexion par un autre. | OBLIGATOIRE |

### Inclusion

| Id | Exigence | Niveau |
|---|---|---|
| IDN-EXT-40 | Au moins un moyen d'authentification fonctionne sur un téléphone simple, sans données mobiles. | OBLIGATOIRE |
| IDN-EXT-41 | L'authentification est gratuite pour l'usager, y compris par USSD et SMS. | RECOMMANDÉ |
