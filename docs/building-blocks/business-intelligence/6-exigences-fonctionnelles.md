# 6. Exigences fonctionnelles

## 6.1 Indicateurs

| Id | Exigence | Niveau |
|---|---|---|
| DEC-IND-01 | Un indicateur est défini une fois : formule, produit source, unité, fréquence, dimensions, responsable. | OBLIGATOIRE |
| DEC-IND-02 | Tout changement de définition crée une nouvelle version et signale la rupture de série. | OBLIGATOIRE |
| DEC-IND-03 | Les dimensions territoriales utilisent le référentiel commun. | OBLIGATOIRE |
| DEC-IND-04 | Chaque indicateur est inscrit au catalogue des données. | OBLIGATOIRE |

## 6.2 Tableaux de bord

| Id | Exigence | Niveau |
|---|---|---|
| DEC-TDB-01 | Chaque valeur affichée indique sa date, sa source et renvoie à sa définition. | OBLIGATOIRE |
| DEC-TDB-02 | Un tableau de bord n'utilise que des indicateurs du référentiel. | OBLIGATOIRE |
| DEC-TDB-03 | Un tableau de bord sans lecteur depuis [12] mois est retiré. | RECOMMANDÉ |
| DEC-TDB-04 | Toute donnée affichée est exportable dans un format ouvert, dans la limite des droits. | RECOMMANDÉ |

## 6.3 Secret statistique et accès

| Id | Exigence | Niveau |
|---|---|---|
| DEC-SEC-01 | Aucune case portant sur moins de [5] personnes ou entreprises n'est affichée. | OBLIGATOIRE |
| DEC-SEC-02 | Le contrôle s'applique aussi aux croisements et aux différences entre deux affichages. | OBLIGATOIRE |
| DEC-SEC-03 | L'accès à un tableau de bord découle de la classification de ses produits sources. | OBLIGATOIRE |

## 6.4 Alertes et diffusion

| Id | Exigence | Niveau |
|---|---|---|
| DEC-ALR-01 | Un seuil d'alerte est fixé par le responsable de l'indicateur ; l'alerte part par la brique Notification. | RECOMMANDÉ |
| DEC-DIF-01 | Les indicateurs classés `ouverte` sont publiés sur le portail public avec leurs données. | RECOMMANDÉ |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| DEC-AGT-01 | Un agent répond à une question chiffrée en lisant le référentiel d'indicateurs, jamais en recalculant lui-même à partir des données. | OBLIGATOIRE |
| DEC-AGT-02 | Toute réponse chiffrée d'un agent cite l'indicateur, sa date, son périmètre et sa source. | OBLIGATOIRE |
| DEC-AGT-03 | Si aucun indicateur ne répond à la question, l'agent le dit et n'estime pas. | OBLIGATOIRE |
| DEC-AGT-04 | Le secret statistique s'applique aux réponses d'un agent. | OBLIGATOIRE |
| DEC-AGT-05 | Un commentaire rédigé par un agent est signalé comme tel. | OBLIGATOIRE |

## 6.6 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| DEC-CTR-01 | Chaque tableau de bord a une version légère, lisible sur mobile en faible débit. | OBLIGATOIRE |
| DEC-CTR-02 | Un tableau de bord s'exporte en document pour une lecture hors ligne, avec sa date de valeur. | RECOMMANDÉ |
| DEC-CTR-03 | Un résumé périodique des indicateurs clés peut être envoyé par SMS aux responsables de terrain. | OPTIONNEL |
