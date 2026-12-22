# 6. Exigences fonctionnelles

## 6.1 Description

| Id | Exigence | Niveau |
|---|---|---|
| CAT-DSC-01 | Tout jeu de données produit ou détenu par une administration est décrit au catalogue sous [délai] après sa création. | OBLIGATOIRE |
| CAT-DSC-02 | Une fiche porte au minimum : titre, description, responsable, intendant, classification, fréquence, couverture, base légale si données personnelles. | OBLIGATOIRE |
| CAT-DSC-03 | Chaque champ d'un jeu est décrit et, s'il existe, relié à un terme du glossaire ou à un référentiel commun. | RECOMMANDÉ |
| CAT-DSC-04 | Les descriptions des services du RSIA et des produits du lac sont collectées automatiquement. | RECOMMANDÉ |

## 6.2 Classification et responsabilités

| Id | Exigence | Niveau |
|---|---|---|
| CAT-CLS-01 | Tout jeu porte un des quatre niveaux de classification ; à défaut, il est traité comme `restreinte`. | OBLIGATOIRE |
| CAT-CLS-02 | La classification est décidée par le responsable de données et revue chaque [année]. | OBLIGATOIRE |
| CAT-CLS-03 | Un jeu `sensible` n'est accessible que dans un espace sécurisé sectoriel ou un environnement de niveau équivalent. | OBLIGATOIRE |
| CAT-CLS-04 | Chaque ministère désigne un administrateur des données. | OBLIGATOIRE |

## 6.3 Accès

| Id | Exigence | Niveau |
|---|---|---|
| CAT-ACC-01 | Toute demande d'accès reçoit une réponse motivée sous [30] jours. | OBLIGATOIRE |
| CAT-ACC-02 | Un accès accordé se traduit par une convention et un droit ouvert sur le RSIA ou sur le lac. | OBLIGATOIRE |
| CAT-ACC-03 | Le registre des accès accordés est consultable par l'IPDCP. | OBLIGATOIRE |

## 6.4 Qualité et lignage

| Id | Exigence | Niveau |
|---|---|---|
| CAT-QLT-01 | Chaque jeu affiche sa date de dernière mise à jour et ses indicateurs de qualité. | RECOMMANDÉ |
| CAT-QLT-02 | Le lignage d'un produit de données remonte jusqu'aux sources. | RECOMMANDÉ |
| CAT-QLT-03 | Tout utilisateur peut signaler une anomalie ; l'intendant y répond. | RECOMMANDÉ |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| CAT-AGT-01 | Le catalogue est interrogeable par un serveur MCP : recherche, lecture d'une fiche, lecture d'un dictionnaire. | OBLIGATOIRE |
| CAT-AGT-02 | Chaque fiche indique les usages par l'IA autorisés : `aucun`, `consultation`, `base_de_connaissance`, `entrainement`. | OBLIGATOIRE |
| CAT-AGT-03 | Un agent ne découvre que les jeux visibles de la personne ou du service pour lequel il agit. | OBLIGATOIRE |
| CAT-AGT-04 | Un agent peut préparer une demande d'accès ; une personne la dépose. | OPTIONNEL |
| CAT-AGT-05 | La description d'un jeu peut être proposée par un agent ; elle est validée par l'intendant avant publication. | OPTIONNEL |

## 6.6 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| CAT-CTR-01 | Le catalogue public se consulte en pages légères et se télécharge en entier pour une lecture hors ligne. | RECOMMANDÉ |

Alimentation hors ligne : sans objet, la description d'un jeu n'étant pas une opération de terrain.
