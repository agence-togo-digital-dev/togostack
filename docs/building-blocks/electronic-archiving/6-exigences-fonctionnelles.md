# 6. Exigences fonctionnelles

## 6.1 Versement

| Id | Exigence | Niveau |
|---|---|---|
| ARC-VRS-01 | Un versement porte au minimum : service versant, type de document, dates, durée de conservation, sort final, niveau de confidentialité. | OBLIGATOIRE |
| ARC-VRS-02 | Le système contrôle le format, l'empreinte et les signatures à l'entrée, et délivre une attestation de prise en charge. | OBLIGATOIRE |
| ARC-VRS-03 | Les formats admis sont publiés ; PDF/A pour les documents, formats ouverts pour les données. | OBLIGATOIRE |
| ARC-VRS-04 | Un document signé est versé avec les éléments qui prouvent la validité de sa signature à la date de signature. | OBLIGATOIRE |

## 6.2 Conservation

| Id | Exigence | Niveau |
|---|---|---|
| ARC-CSV-01 | Chaque événement de la vie d'une archive est inscrit à un journal chaîné et horodaté. | OBLIGATOIRE |
| ARC-CSV-02 | Une conversion de format conserve l'original et trace l'opération. | OBLIGATOIRE |
| ARC-CSV-03 | Un gel suspend l'élimination jusqu'à sa levée. | OBLIGATOIRE |

## 6.3 Accès

| Id | Exigence | Niveau |
|---|---|---|
| ARC-ACC-01 | Le service versant accède à ses archives ; tout autre accès exige son accord ou une base légale. | OBLIGATOIRE |
| ARC-ACC-02 | Une copie communiquée est accompagnée d'une attestation d'intégrité cachetée. | OBLIGATOIRE |
| ARC-ACC-03 | Une personne obtient copie des documents qui la concernent, par la démarche prévue. | RECOMMANDÉ |

## 6.4 Sort final

| Id | Exigence | Niveau |
|---|---|---|
| ARC-FIN-01 | Aucune élimination n'a lieu sans accord du service versant et visa de l'autorité des archives. | OBLIGATOIRE |
| ARC-FIN-02 | L'élimination porte sur toutes les copies et donne lieu à une attestation conservée. | OBLIGATOIRE |
| ARC-FIN-03 | Les archives à conserver définitivement sont transférées à l'autorité des archives, avec leurs preuves. | OBLIGATOIRE |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| ARC-AGT-01 | Pour toute action d'un agent sur un dossier, sont versés : la demande, les sources consultées, la réponse, la version de l'agent et du modèle. | OBLIGATOIRE |
| ARC-AGT-02 | Un agent recherche dans les archives avec les droits de la personne ou du service pour lequel il agit, jamais davantage. | OBLIGATOIRE |
| ARC-AGT-03 | Un agent ne déclenche ni élimination, ni gel, ni modification de durée. | OBLIGATOIRE |
| ARC-AGT-04 | Les archives ne servent à l'entraînement d'un modèle qu'avec l'accord du service versant et l'avis de l'IPDCP. | OBLIGATOIRE |

## 6.6 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| ARC-CTR-01 | Un site à faible débit verse par lots, en différé, avec reprise après coupure. | OBLIGATOIRE |
| ARC-CTR-02 | Un document produit hors ligne reçoit son empreinte sur place ; l'empreinte est contrôlée au versement. | OBLIGATOIRE |
| ARC-CTR-03 | Un site sans liaison peut verser par support chiffré transporté [modalité à valider avec l'ANCy]. | OPTIONNEL |

Consultation hors ligne : sans objet, l'accès exigeant le contrôle des droits.
