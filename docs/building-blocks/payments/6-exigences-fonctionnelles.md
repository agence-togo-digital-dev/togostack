# 6. Exigences fonctionnelles

## 6.1 Encaissement

| Id | Exigence | Niveau |
|---|---|---|
| PAI-ENC-01 | Toute demande de paiement porte une référence unique, un montant, un objet et une date limite. | OBLIGATOIRE |
| PAI-ENC-02 | Le service est informé du règlement par un message signé, et non par l'écran de l'usager. | OBLIGATOIRE |
| PAI-ENC-03 | Au moins un moyen de paiement fonctionne sur un téléphone simple. | OBLIGATOIRE |
| PAI-ENC-04 | L'usager reçoit un reçu sur le canal de son choix. | OBLIGATOIRE |
| PAI-ENC-05 | Un tiers peut régler pour l'usager avec la seule référence. | RECOMMANDÉ |

## 6.2 Versement

| Id | Exigence | Niveau |
|---|---|---|
| PAI-VER-01 | Un lot de versements est préparé par une personne et validé par une autre. | OBLIGATOIRE |
| PAI-VER-02 | Avant versement, le compte du bénéficiaire est contrôlé : il existe et correspond à la personne. | OBLIGATOIRE |
| PAI-VER-03 | Un versement en échec est signalé avec son motif et peut être réémis. | OBLIGATOIRE |
| PAI-VER-04 | Le bénéficiaire est prévenu du versement et de son objet. | OBLIGATOIRE |
| PAI-VER-05 | Le bénéficiaire choisit le compte sur lequel il est payé. | RECOMMANDÉ |

## 6.3 Rapprochement et remboursement

| Id | Exigence | Niveau |
|---|---|---|
| PAI-RAP-01 | Chaque opération est rapprochée de l'écriture comptable sous [1] jour ouvré. | OBLIGATOIRE |
| PAI-RAP-02 | Tout écart est signalé et traité sous [délai]. | OBLIGATOIRE |
| PAI-RAP-03 | Un remboursement est validé par une personne habilitée et versé sur le moyen d'origine. | OBLIGATOIRE |

## 6.4 Prestataires de paiement

| Id | Exigence | Niveau |
|---|---|---|
| PAI-PRE-01 | Un prestataire est agréé par l'autorité monétaire et lié par convention. | OBLIGATOIRE |
| PAI-PRE-02 | Un nouveau prestataire s'ajoute sans modification des services. | OBLIGATOIRE |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| PAI-AGT-01 | Un agent peut créer une demande de paiement et en donner la référence à l'usager. | OPTIONNEL |
| PAI-AGT-02 | Un agent ne règle jamais à la place de l'usager : celui-ci confirme sur son propre moyen de paiement. | OBLIGATOIRE |
| PAI-AGT-03 | Un agent n'ordonne ni versement ni remboursement. | OBLIGATOIRE |
| PAI-AGT-04 | Un agent peut lire l'état d'un paiement de l'usager qu'il assiste. | OPTIONNEL |

## 6.6 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| PAI-CTR-01 | Le paiement par USSD fonctionne sans données mobiles. | OBLIGATOIRE |
| PAI-CTR-02 | Une référence émise hors ligne par un guichet mobile se règle plus tard, sur tout canal. | RECOMMANDÉ |
| PAI-CTR-03 | Un service hors ligne ne considère un paiement comme acquis qu'après confirmation reçue de la brique. | OBLIGATOIRE |

Paiement électronique hors ligne : sans objet, l'opération exigeant l'accord du prestataire.
