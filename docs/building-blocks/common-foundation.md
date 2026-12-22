# Socle commun

> **Statut :** projet, version 0.2, 19 décembre 2026. Tiré de la brique Identité ; à soumettre à l'ANCy et à l'IPDCP. Ne vaut pas référentiel adopté.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

Le socle commun regroupe les exigences qui s'appliquent à toutes les briques de la TOGOSTACK. Une fiche de brique ne les répète pas : elle y renvoie et n'énonce que ses exigences propres.

Chaque exigence porte un identifiant `SOC-DOMAINE-NN` et un niveau : **OBLIGATOIRE**, **RECOMMANDÉ** ou **OPTIONNEL**.

## 1. Sécurité des échanges

| Id | Exigence | Niveau |
|---|---|---|
| SOC-SEC-01 | Tout échange de serveur à serveur est protégé par mTLS. | OBLIGATOIRE |
| SOC-SEC-02 | Les certificats sont émis par la PKI gouvernementale opérée par la CDA. | OBLIGATOIRE |
| SOC-SEC-03 | TLS 1.2 au minimum, TLS 1.3 privilégié. | OBLIGATOIRE |
| SOC-SEC-04 | La révocation d'un certificat coupe immédiatement l'accès de la machine concernée. | OBLIGATOIRE |
| SOC-SEC-05 | Les machines s'authentifient par certificat ou par clé ; les secrets partagés sont interdits. | OBLIGATOIRE |
| SOC-SEC-06 | Les clés privées sont générées et conservées dans un dispositif protégé ; elles ne sont jamais exportées en clair. | OBLIGATOIRE |
| SOC-SEC-07 | Aucun secret n'est transmis par courrier électronique ni conservé dans un dépôt de code. | OBLIGATOIRE |
| SOC-SEC-08 | Les administrateurs et exploitants s'authentifient à deux facteurs, avec un moyen résistant à l'hameçonnage. | OBLIGATOIRE |
| SOC-SEC-09 | Les droits d'administration suivent le principe du moindre privilège ; les actions d'administration sont journalisées. | OBLIGATOIRE |
| SOC-SEC-10 | Chaque brique fait l'objet d'un audit de sécurité avant sa mise en production, puis [une fois par an]. | OBLIGATOIRE |
| SOC-SEC-11 | Les correctifs de sécurité critiques sont appliqués sous [délai à fixer avec l'ANCy]. | OBLIGATOIRE |

## 2. Authentification des usagers

| Id | Exigence | Niveau |
|---|---|---|
| SOC-AUT-01 | Toute brique qui authentifie un usager passe par TogoConnect (brique Identité). | OBLIGATOIRE |
| SOC-AUT-02 | Aucune brique ne tient de base de comptes ou de mots de passe pour les usagers. | OBLIGATOIRE |
| SOC-AUT-03 | Chaque service déclare le niveau de garantie qu'il exige, en proportion du risque de la démarche. | OBLIGATOIRE |
| SOC-AUT-04 | Un service qui traite des données sensibles exige au moins le niveau substantiel, donc deux facteurs. | OBLIGATOIRE |

## 3. Protection des données

| Id | Exigence | Niveau |
|---|---|---|
| SOC-DON-01 | Seules les données nécessaires à la finalité déclarée sont collectées et transmises. | OBLIGATOIRE |
| SOC-DON-02 | Tout traitement de données personnelles dispose d'une base légale et a fait l'objet des formalités auprès de l'IPDCP. | OBLIGATOIRE |
| SOC-DON-03 | Une personne est désignée par l'identifiant dérivé remis par la brique Identité, et non par le NIU, sauf base légale. | OBLIGATOIRE |
| SOC-DON-04 | Les échanges de données personnelles entre administrations passent par le RSIA, sous convention de partage de données. | OBLIGATOIRE |

## 4. Journalisation

| Id | Exigence | Niveau |
|---|---|---|
| SOC-JRN-01 | Les accès et les actions sont journalisés : date, acteur, objet, résultat. | OBLIGATOIRE |
| SOC-JRN-02 | Les journaux sont conservés [durée à fixer avec l'IPDCP] et protégés contre l'altération. | OBLIGATOIRE |
| SOC-JRN-03 | Les horodatages sont exprimés en temps universel, sur des horloges synchronisées. | OBLIGATOIRE |

## 5. Disponibilité et exploitation

| Id | Exigence | Niveau |
|---|---|---|
| SOC-DSP-01 | Chaque brique déclare une disponibilité cible chiffrée. | OBLIGATOIRE |
| SOC-DSP-02 | Les maintenances sont annoncées au moins [5] jours à l'avance. | RECOMMANDÉ |
| SOC-DSP-03 | Chaque brique offre un environnement de test ; le passage en production exige un test préalable. | OBLIGATOIRE |
| SOC-DSP-04 | Les incidents sont traités selon la procédure de gestion des incidents du RSIA. | OBLIGATOIRE |

## 6. Inclusion

| Id | Exigence | Niveau |
|---|---|---|
| SOC-INC-01 | Les écrans destinés aux usagers sont utilisables sur mobile et en connexion dégradée. | OBLIGATOIRE |
| SOC-INC-02 | Les écrans sont disponibles en français, et en [langues nationales à fixer] avec assistance vocale. | RECOMMANDÉ |
| SOC-INC-03 | Tout parcours en ligne peut être réalisé avec l'aide d'un agent habilité. | OBLIGATOIRE |

## 7. Standards et interfaces

| Id | Exigence | Niveau |
|---|---|---|
| SOC-STD-01 | Les briques s'appuient sur des standards ouverts. | OBLIGATOIRE |
| SOC-STD-02 | Une fiche fixe un contrat et n'impose aucun produit. | OBLIGATOIRE |
| SOC-STD-03 | Les interfaces propres à une brique sont décrites par un fichier OpenAPI. | OBLIGATOIRE |
| SOC-STD-04 | Les objets propres à une brique sont décrits par un JSON Schema, qui fait foi. | OBLIGATOIRE |
| SOC-STD-05 | Les interfaces sont versionnées ; le retrait d'une version est annoncé [6] mois à l'avance. | OBLIGATOIRE |

## 8. Convention de nommage

| Id | Règle | Niveau |
|---|---|---|
| SOC-NOM-01 | Un champ défini par un standard garde le nom du standard, en anglais (`given_name`, `client_id`). | OBLIGATOIRE |
| SOC-NOM-02 | Tout autre champ est nommé en français, en minuscules, sans accent, les mots séparés par un tiret bas (`type_fournisseur`). | OBLIGATOIRE |
| SOC-NOM-03 | Un champ ajouté par la TOGOSTACK dans une structure standard porte le préfixe `tg_` (`tg_secteur`). | OBLIGATOIRE |
| SOC-NOM-04 | Les dates suivent la norme ISO 8601. | OBLIGATOIRE |
| SOC-NOM-05 | Les exigences sont identifiées par `CODE-DOMAINE-NN`, où `CODE` est le code de la brique. | OBLIGATOIRE |
| SOC-NOM-06 | Les listes de valeurs sont fermées, en français, sans accent (`actif`, `revoque`). | OBLIGATOIRE |

### Codes des briques

| Code | Brique |
|---|---|
| `SOC` | Socle commun |
| `IDN` | Identité |
| [à attribuer] | Autres briques, au fil de leur rédaction |

## 9. Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| SOC-IA-01 | Chaque fiche décrit comment la brique est utilisée par des agents IA et des serveurs MCP. | OBLIGATOIRE |
| SOC-IA-02 | Un agent est identifié par un certificat et n'agit pour un usager qu'avec un jeton délégué par la brique Identité. | OBLIGATOIRE |
| SOC-IA-03 | Les actions d'un agent sont journalisées avec l'identité de l'agent et celle de la personne concernée. | OBLIGATOIRE |
| SOC-IA-04 | Les actes à fort enjeu exigent une confirmation humaine. | OBLIGATOIRE |

## 10. Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| SOC-CTR-01 | Chaque fiche décrit le fonctionnement de la brique en faible débit et hors ligne, ou indique « sans objet » en le justifiant. | OBLIGATOIRE |
| SOC-CTR-02 | Les opérations réalisées hors ligne sont journalisées localement et synchronisées au retour de la connexion. | OBLIGATOIRE |

## 11. Versions

| Règle | Contenu |
|---|---|
| 0.x | Projet : arbitrages en cours ou existant non vérifié |
| 1.0 | Fiche adoptée après revue technique et avis de l'ANCy et de l'IPDCP |
| 1.x | Ajouts compatibles |
| 2.0 | Changement qui oblige les services raccordés à évoluer |
