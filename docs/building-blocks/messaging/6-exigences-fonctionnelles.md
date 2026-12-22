# 6. Exigences fonctionnelles

## 6.1 Envoi

| Id | Exigence | Niveau |
|---|---|---|
| NOT-ENV-01 | Un envoi désigne la personne par son identifiant dérivé dans le secteur du service émetteur, et indique un modèle et des valeurs. | OBLIGATOIRE |
| NOT-ENV-02 | Tout message part d'un modèle approuvé par l'administration émettrice. Une réponse libre, dans une conversation ouverte par l'usager, utilise un modèle prévu à cet effet. | OBLIGATOIRE |
| NOT-ENV-03 | Un message est classé `prioritaire`, `normal` ou `differe`. | OBLIGATOIRE |
| NOT-ENV-04 | La brique rend compte de la remise : `envoye`, `remis`, `lu`, `echec`. | OBLIGATOIRE |
| NOT-ENV-05 | En cas d'échec, la brique essaie le canal suivant des préférences. | RECOMMANDÉ |
| NOT-ENV-06 | La réception est gratuite pour l'usager. | OBLIGATOIRE |
| NOT-ENV-07 | Chaque modèle indique si le message est indispensable à la démarche ; l'administration émettrice en répond. | OBLIGATOIRE |
| NOT-ENV-08 | Un message nomme l'administration qui l'envoie et la démarche concernée, sans donnée sensible. | OBLIGATOIRE |

## 6.2 Préférences

| Id | Exigence | Niveau |
|---|---|---|
| NOT-PRF-01 | L'usager choisit ses canaux et sa langue, et les modifie à tout moment. | OBLIGATOIRE |
| NOT-PRF-02 | Une coordonnée n'est utilisée qu'après vérification. | OBLIGATOIRE |
| NOT-PRF-03 | L'usager peut refuser les messages non indispensables à ses démarches. | OBLIGATOIRE |
| NOT-PRF-04 | À défaut de préférence, le canal est le SMS, vers le numéro vérifié transmis par la brique Identité ou, sinon, vers celui que l'usager a donné au service émetteur et que ce service a vérifié. | RECOMMANDÉ |
| NOT-PRF-05 | Un changement de coordonnée est signalé sur l'ancienne coordonnée, pour qu'un usager puisse réagir à une fraude. | OBLIGATOIRE |
| NOT-PRF-06 | Une coordonnée en échec répété n'est plus utilisée avant une nouvelle vérification, car un numéro abandonné peut être attribué à une autre personne. | RECOMMANDÉ |

## 6.3 Boîte de réception et preuve

| Id | Exigence | Niveau |
|---|---|---|
| NOT-BAL-01 | Tout message et tout acte remis à l'usager figurent dans sa boîte de réception. | RECOMMANDÉ |
| NOT-BAL-02 | La boîte s'ouvre par TogoConnect, au niveau exigé par le document consulté. | OBLIGATOIRE |
| NOT-BAL-03 | Une notification à valeur de preuve est horodatée à sa mise à disposition et à sa première lecture. | OBLIGATOIRE |
| NOT-BAL-04 | L'usager sans accès en ligne peut retirer le document à un guichet ou un point relais. | OBLIGATOIRE |
| NOT-BAL-05 | La boîte existe dès le premier message, même si l'usager ne s'est jamais connecté ; il en retrouve le contenu à sa première connexion. | RECOMMANDÉ |
| NOT-BAL-06 | Une notification à valeur de preuve n'est faite en ligne qu'à l'usager qui a accepté ce mode. Les autres la reçoivent au guichet ou par courrier. | OBLIGATOIRE |
| NOT-BAL-07 | Une personne morale a sa propre boîte, désignée par son identifiant au registre des entreprises. Une personne l'ouvre en vertu d'un mandat (IDN-MOR-05) ; elle perd cet accès à la fin du mandat. | OBLIGATOIRE |

## 6.4 Messages entrants

| Id | Exigence | Niveau |
|---|---|---|
| NOT-ENT-01 | Une réponse de l'usager est rattachée au dossier d'origine. | RECOMMANDÉ |
| NOT-ENT-02 | Le mot `STOP` ou son équivalent suspend les messages non indispensables. | OBLIGATOIRE |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| NOT-AGT-01 | Un agent IA n'écrit à un usager que par la brique, depuis un expéditeur officiel. | OBLIGATOIRE |
| NOT-AGT-02 | Un message rédigé librement par un agent IA indique qu'il provient d'un assistant automatique. | OBLIGATOIRE |
| NOT-AGT-03 | Un agent IA ne prend l'initiative d'un message que dans le cadre d'un dossier ouvert, dans la limite de [n] messages par jour et par usager. | OBLIGATOIRE |
| NOT-AGT-04 | Un message entrant peut être confié à un agent IA ; l'usager peut demander une personne à tout moment. | OBLIGATOIRE |
| NOT-AGT-05 | Un agent IA sans usager agit avec son jeton propre, pour sa tâche déclarée (IDN-AGT-06). Il n'envoie qu'un message tiré d'un modèle approuvé, ou relu par un agent public. | OBLIGATOIRE |
| NOT-AGT-06 | Un agent IA ne lit la boîte de réception qu'avec le jeton délégué de l'usager. | OBLIGATOIRE |
| NOT-AGT-07 | Un agent IA peut préparer une suppression ou un changement de coordonnée ; l'usager le confirme lui-même, hors de la conversation (CAG-MCP-04). | OBLIGATOIRE |

## 6.6 Mode contraint

Le SMS, l'USSD et la voix sont les canaux de référence : la brique est conçue pour le faible débit.

| Id | Exigence | Niveau |
|---|---|---|
| NOT-CTR-01 | Tout modèle a une version qui tient en un SMS de [160] caractères. | OBLIGATOIRE |
| NOT-CTR-02 | Un message destiné à un téléphone hors réseau est conservé et représenté pendant [72] heures. | OBLIGATOIRE |
| NOT-CTR-03 | Un guichet hors ligne met ses envois en file d'attente ; ils partent au retour de la connexion, s'ils sont encore utiles. | RECOMMANDÉ |
| NOT-CTR-04 | Un modèle court qui contient des lettres absentes de l'alphabet standard du SMS, comme `ɖ` ou `ŋ` en éwé, tient en [70] caractères au lieu de [160]. | OBLIGATOIRE |
| NOT-CTR-05 | L'usager peut consulter la liste de ses messages au guichet, avec l'aide d'un agent habilité. | RECOMMANDÉ |

## 6.7 Conservation et effacement

La brique comprend deux espaces, qui ne suivent pas les mêmes règles.

| | Système d'envoi | Boîte de réception |
|---|---|---|
| **À quoi il sert** | Acheminer un message | Garder les messages et les actes de l'usager |
| **Qui décide de l'effacement** | La brique, après [durée] | L'usager seul |
| **Ce qui reste** | Le suivi de remise, sans contenu ni coordonnée | Tout, jusqu'à la suppression par l'usager |

| Id | Exigence | Niveau |
|---|---|---|
| NOT-EFF-01 | Le système d'envoi et la boîte de réception sont deux espaces séparés, avec leurs propres droits d'accès et durées de conservation. | OBLIGATOIRE |
| NOT-EFF-02 | Après la remise ou l'échec définitif, le système d'envoi efface sous [durée] le contenu, les valeurs et les coordonnées utilisées. | OBLIGATOIRE |
| NOT-EFF-03 | Le suivi de remise garde la référence du message, le service, les canaux essayés, les dates et le résultat, et rien d'autre. | OBLIGATOIRE |
| NOT-EFF-04 | La boîte garde un message ou un acte jusqu'à ce que l'usager le supprime. Ni la brique ni le service émetteur ne le suppriment ou ne le modifient ; un service corrige une erreur par un nouveau message. | OBLIGATOIRE |
| NOT-EFF-05 | Un élément supprimé reste récupérable pendant [30] jours, puis il est effacé définitivement. Avant de confirmer, l'usager est averti de cet effet. | RECOMMANDÉ |
| NOT-EFF-06 | La suppression d'un document n'efface pas la preuve de sa notification. Cette preuve contient les dates et l'empreinte du document, pas le document. | OBLIGATOIRE |
| NOT-EFF-07 | L'usager peut télécharger un document, ou tout le contenu de sa boîte, dans un format ouvert. | OBLIGATOIRE |
| NOT-EFF-08 | Le contenu de la boîte est chiffré ; le personnel qui exploite la brique ne peut pas le lire. | OBLIGATOIRE |
| NOT-EFF-09 | Les coordonnées et les préférences que l'usager a déclarées sont gardées jusqu'à ce qu'il les change ou les retire. | OBLIGATOIRE |

## 6.8 Correspondance entre secteurs

La brique sert des services de tous les secteurs. Elle forme elle-même un secteur, `notification`, pour que ses données ne se croisent pas avec celles d'un autre.

| Id | Exigence | Niveau |
|---|---|---|
| NOT-COR-01 | La brique fait traduire l'identifiant reçu du service émetteur par le service de correspondance de TogoConnect (IDN 6.13), avec la finalité `envoi_message` et la référence du message. | OBLIGATOIRE |
| NOT-COR-02 | Une fois la traduction faite, l'identifiant du service émetteur n'est pas conservé à côté de celui de la brique (IDN-COR-05). | OBLIGATOIRE |
| NOT-COR-03 | Le service émetteur ne reçoit que la référence du message et le suivi : ni l'identifiant de la brique, ni les coordonnées, ni les préférences, ni les autres messages de l'usager. | OBLIGATOIRE |
| NOT-COR-04 | Si TogoConnect est indisponible, les messages attendent et partent à son retour, les messages `prioritaire` en premier. | RECOMMANDÉ |
| NOT-COR-05 | Une personne morale est désignée par le même identifiant dans tous les secteurs ; aucune correspondance n'est demandée. | OBLIGATOIRE |
