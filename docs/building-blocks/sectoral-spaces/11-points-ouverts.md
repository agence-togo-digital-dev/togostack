# 11. Points ouverts

## 11.1 Décisions arrêtées

| Sujet | Décision | Date |
|---|---|---|
| Principe | Des espaces sécurisés sectoriels hébergent les registres de référence ; des acteurs externes y sont certifiés | Antérieure |
| Ordre | Santé en premier ; les autres secteurs ensuite, l'un après l'autre | Antérieure |
| Santé | Le DMP national est placé dans l'espace santé ; chaque hôpital peut avoir son fournisseur ; l'espace conserve de manière centralisée les informations réutilisables | Antérieure |
| Standard santé | FHIR | Antérieure |
| Acteurs privés | Réseau VPN ou SD-WAN, TLS côté serveur et côté client | Antérieure |

## 11.2 Points à vérifier sur l'existant

| Point | Auprès de | Chapitres concernés |
|---|---|---|
| Logiciels hospitaliers en service et leur capacité FHIR | Ministère chargé de la santé | 6.2, 8 |
| Registres existants : formations sanitaires, professionnels, système d'information sanitaire de routine | Ministère chargé de la santé | 6.1 |
| Articulation avec l'assurance maladie universelle | [Organisme gestionnaire] | 2, 6.4 |
| Régime juridique de l'accord du patient et de l'hébergement des données de santé | Ministère chargé de la santé, IPDCP | 6.4, 10 |

## 11.3 Valeurs à fixer

| Valeur | Par |
|---|---|
| Régime d'accord : accord préalable ou droit d'opposition | Ministère chargé de la santé, IPDCP |
| Organisme de certification, durée de validité | Régulateur, ministère sectoriel |
| Opérateur technique ; gardien des clés | [instance à désigner], ANCy |
| Deuxième secteur traité | Régulateur |

## 11.4 Reste à produire
Profil FHIR togolais ; schémas JSON et fichier OpenAPI des interfaces propres (version 0.2).
