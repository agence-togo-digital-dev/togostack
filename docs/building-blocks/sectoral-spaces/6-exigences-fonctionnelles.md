# 6. Exigences fonctionnelles

## 6.1 Registres sectoriels

| Id | Exigence | Niveau |
|---|---|---|
| ESP-REG-01 | Les registres de l'espace respectent le contrat commun de la brique Registres et référentiels. | OBLIGATOIRE |
| ESP-REG-02 | Le registre des patients rattache chaque patient à son identifiant dérivé du secteur santé. | OBLIGATOIRE |
| ESP-REG-03 | Un patient sans NIU reçoit un identifiant provisoire, rattaché au NIU dès qu'il en obtient un. | OBLIGATOIRE |
| ESP-REG-04 | Le registre des professionnels atteste la qualité et le droit d'exercer de chaque professionnel. | OBLIGATOIRE |

## 6.2 Certification des acteurs

| Id | Exigence | Niveau |
|---|---|---|
| ESP-CRT-01 | Un acteur n'accède à l'espace qu'après certification de son organisation et de son logiciel. | OBLIGATOIRE |
| ESP-CRT-02 | La certification contrôle la conformité au standard d'échange, la sécurité et l'hébergement. | OBLIGATOIRE |
| ESP-CRT-03 | Un acteur privé se raccorde par un réseau privé (VPN ou SD-WAN), avec TLS authentifié côté serveur et côté client. | OBLIGATOIRE |
| ESP-CRT-04 | La certification est renouvelée tous les [2] ans et à chaque version majeure du logiciel. | OBLIGATOIRE |
| ESP-CRT-05 | Chaque formation sanitaire choisit librement son fournisseur parmi les logiciels certifiés. | OBLIGATOIRE |

## 6.3 Données partagées (santé : DMP national)

| Id | Exigence | Niveau |
|---|---|---|
| ESP-DMP-01 | L'espace conserve pour chaque patient un résumé conforme au profil International Patient Summary. | OBLIGATOIRE |
| ESP-DMP-02 | Chaque logiciel certifié alimente le résumé à chaque prise en charge. | OBLIGATOIRE |
| ESP-DMP-03 | Chaque donnée porte son auteur, sa date et sa formation sanitaire d'origine. | OBLIGATOIRE |
| ESP-DMP-04 | Les documents (comptes rendus, résultats) sont versés ou référencés dans l'espace. | RECOMMANDÉ |
| ESP-DMP-05 | Une donnée n'est jamais effacée par un autre acteur que son auteur ; une correction conserve l'historique. | OBLIGATOIRE |

## 6.4 Accord et accès

| Id | Exigence | Niveau |
|---|---|---|
| ESP-ACC-01 | Un professionnel n'accède au dossier que s'il prend en charge le patient et que celui-ci ne s'y est pas opposé [régime d'accord à fixer]. | OBLIGATOIRE |
| ESP-ACC-02 | Les droits dépendent de la profession et de la formation sanitaire. | OBLIGATOIRE |
| ESP-ACC-03 | L'accès en urgence est possible ; il est motivé, signalé au patient et contrôlé après coup. | OBLIGATOIRE |
| ESP-ACC-04 | Le patient consulte son dossier et le journal des accès. | OBLIGATOIRE |
| ESP-ACC-05 | Le patient peut masquer un document à certains professionnels. | RECOMMANDÉ |
| ESP-ACC-06 | Un assureur ou un employeur n'accède jamais au dossier médical. | OBLIGATOIRE |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| ESP-AGT-01 | Un agent est un acteur de l'espace : il est certifié comme tel et rattaché à un organisme responsable. | OBLIGATOIRE |
| ESP-AGT-02 | Le modèle qui traite des données nominatives s'exécute dans l'espace ou dans un environnement de niveau équivalent, sur le territoire national. | OBLIGATOIRE |
| ESP-AGT-03 | Un agent agit sous l'identité et les droits du professionnel qui l'emploie, pour le patient en cours de prise en charge. | OBLIGATOIRE |
| ESP-AGT-04 | Un agent ne pose pas de diagnostic et ne prescrit pas ; ce qu'il produit est une aide, validée par un professionnel. | OBLIGATOIRE |
| ESP-AGT-05 | Tout ce qu'un agent inscrit au dossier porte la mention de son origine et le nom du professionnel qui l'a validé. | OBLIGATOIRE |
| ESP-AGT-06 | Les données de l'espace ne servent à l'entraînement d'un modèle que pseudonymisées, par un produit de données autorisé. | OBLIGATOIRE |

## 6.6 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| ESP-CTR-01 | Un logiciel certifié fonctionne sans connexion et garde localement les dossiers de ses patients en cours. | OBLIGATOIRE |
| ESP-CTR-02 | Les données saisies hors ligne sont synchronisées au retour de la connexion, sans écraser les apports des autres acteurs. | OBLIGATOIRE |
| ESP-CTR-03 | Les données gardées sur un terminal sont chiffrées et effacées à distance en cas de perte. | OBLIGATOIRE |
| ESP-CTR-04 | Le patient peut porter son résumé sur un support personnel (code imprimé ou carte), lisible hors ligne par un acteur certifié. | RECOMMANDÉ |
| ESP-CTR-05 | Les échanges sont compressés et limités aux changements. | RECOMMANDÉ |
