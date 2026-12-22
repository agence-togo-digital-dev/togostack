# 6. Exigences fonctionnelles

## 6.1 Définition d'une démarche

| Id | Exigence | Niveau |
|---|---|---|
| DEM-DEF-01 | Une démarche n'est publiée qu'avec sa base légale, son coût, ses pièces et son délai d'engagement. | OBLIGATOIRE |
| DEM-DEF-02 | Chaque pièce demandée est justifiée ; une pièce qu'un registre de référence atteste est remplacée par une vérification. | OBLIGATOIRE |
| DEM-DEF-03 | Une administration crée ou modifie une démarche sans développement, dans un atelier de conception. | RECOMMANDÉ |
| DEM-DEF-04 | La définition est testée avec des usagers avant publication. | RECOMMANDÉ |
| DEM-DEF-05 | La fiche publique d'une démarche indique le délai pour contester une décision et, si la démarche est payante, le sort des frais en cas d'annulation. | OBLIGATOIRE |

## 6.2 Dépôt

| Id | Exigence | Niveau |
|---|---|---|
| DEM-DEP-01 | L'usager reçoit un accusé de dépôt avec un numéro de dossier. | OBLIGATOIRE |
| DEM-DEP-02 | Le formulaire est prérempli à partir de l'identité pivot et des registres, avec l'accord de l'usager. | RECOMMANDÉ |
| DEM-DEP-03 | Une demande peut être enregistrée en brouillon et reprise. | OBLIGATOIRE |
| DEM-DEP-04 | Un dépôt par mandataire ou au guichet désigne la personne concernée et celle qui agit. | OBLIGATOIRE |
| DEM-DEP-05 | Une demande faite pour une personne morale désigne l'entreprise par son identifiant au registre des entreprises et la personne qui la représente (IDN-MOR-05). | OBLIGATOIRE |
| DEM-DEP-06 | Le dossier transmis à une administration désigne la personne par son identifiant dérivé dans le secteur de cette administration, obtenu auprès de la brique Identité (IDN 6.13). | OBLIGATOIRE |

## 6.3 Instruction et décision

| Id | Exigence | Niveau |
|---|---|---|
| DEM-INS-01 | Chaque étape a un responsable et un délai ; un dépassement alerte le responsable hiérarchique. | OBLIGATOIRE |
| DEM-INS-02 | Une demande de complément suspend le délai et précise ce qui manque. | OBLIGATOIRE |
| DEM-INS-03 | Toute décision défavorable ou partielle est motivée, et indique les voies de recours et la date limite pour contester. | OBLIGATOIRE |
| DEM-INS-04 | L'acte délivré porte le cachet de l'administration et un code de vérification. | OBLIGATOIRE |
| DEM-INS-05 | Le dossier clos est versé à l'archivage avec sa durée de conservation. | OBLIGATOIRE |
| DEM-INS-06 | Toute décision, favorable ou non, est prise et signée par un agent public habilité, dont le nom figure au dossier. | OBLIGATOIRE |
| DEM-INS-07 | Un dossier refusé ou accepté en partie n'est clos qu'après l'expiration du délai de recours ou la réponse au recours. | OBLIGATOIRE |

## 6.4 Suivi et mesure

| Id | Exigence | Niveau |
|---|---|---|
| DEM-SUI-01 | L'usager consulte l'état de son dossier sur tous les canaux, dont USSD. | OBLIGATOIRE |
| DEM-SUI-02 | Chaque changement d'état est notifié. | OBLIGATOIRE |
| DEM-SUI-03 | Les délais réels par démarche sont publiés chaque [trimestre]. | RECOMMANDÉ |
| DEM-SUI-04 | Le nombre de recours et la part de décisions révisées sont publiés avec les délais. | RECOMMANDÉ |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| DEM-AGT-01 | Chaque démarche publiée est exposée comme outil d'un serveur MCP, généré à partir de sa définition. | RECOMMANDÉ |
| DEM-AGT-02 | Un agent IA peut renseigner, préremplir et déposer une demande avec le jeton délégué de l'usager. | OPTIONNEL |
| DEM-AGT-03 | L'usager relit et confirme la demande avant son dépôt par un agent IA. | OBLIGATOIRE |
| DEM-AGT-04 | Un agent IA peut préparer l'instruction : contrôles, synthèse, projet de décision. | OPTIONNEL |
| DEM-AGT-05 | Un agent IA ne prend aucune décision sur un dossier, favorable ou non ; il transmet à un instructeur. | OBLIGATOIRE |
| DEM-AGT-06 | Le dossier indique les étapes réalisées par un agent IA. | OBLIGATOIRE |
| DEM-AGT-07 | Un agent IA peut préparer une annulation ou un recours ; l'usager le confirme lui-même, hors de la conversation avec l'agent IA (CAG-MCP-04). | OBLIGATOIRE |
| DEM-AGT-08 | Un agent IA sans usager agit avec son jeton propre, pour la tâche déclarée par l'administration responsable (IDN-AGT-06) : par exemple signaler les dossiers incomplets ou les délais dépassés. | OBLIGATOIRE |
| DEM-AGT-09 | Un agent IA sans usager ne change pas le statut d'un dossier et n'écrit pas à l'usager une demande de complément qu'un agent public n'a pas validée. | OBLIGATOIRE |

## 6.6 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| DEM-CTR-01 | Les formulaires s'affichent en moins de [200] ko et tolèrent une coupure sans perte de saisie. | OBLIGATOIRE |
| DEM-CTR-02 | Un guichet mobile saisit des demandes hors ligne et les dépose au retour de la connexion. | RECOMMANDÉ |
| DEM-CTR-03 | Une demande saisie hors ligne ne reçoit son numéro de dossier définitif qu'après synchronisation ; l'usager reçoit un reçu provisoire. | OBLIGATOIRE |
| DEM-CTR-04 | Les pièces photographiées sont compressées sur le terminal. | RECOMMANDÉ |
| DEM-CTR-05 | L'usager peut annuler sa demande par USSD. Pour contester une décision, le canal USSD lui donne la date limite et le guichet compétent. | RECOMMANDÉ |
| DEM-CTR-06 | Un recours saisi hors ligne au guichet est réputé déposé à la date du reçu provisoire. | OBLIGATOIRE |
| DEM-CTR-07 | Une annulation saisie hors ligne ne prend effet qu'à la synchronisation ; si la décision a été prise entre-temps, elle est refusée et l'usager en est informé. | OBLIGATOIRE |

## 6.7 Annulation d'une demande par l'usager

| Id | Exigence | Niveau |
|---|---|---|
| DEM-ANN-01 | L'usager peut annuler sa demande tant que la décision n'est pas signée, sur tous les canaux où il peut la suivre et au guichet. | OBLIGATOIRE |
| DEM-ANN-02 | Avant de confirmer, l'usager lit les effets : dossier clos, aucun acte délivré, sort des frais payés. | OBLIGATOIRE |
| DEM-ANN-03 | L'usager n'est pas tenu d'expliquer son choix. | OBLIGATOIRE |
| DEM-ANN-04 | La confirmation clôt le dossier aussitôt, arrête les tâches en cours et prévient l'instructeur ; l'usager reçoit un accusé. | OBLIGATOIRE |
| DEM-ANN-05 | Les frais sont remboursés si l'instruction n'a pas commencé. Au-delà, la fiche publique de la démarche dit s'ils restent dus. | RECOMMANDÉ |
| DEM-ANN-06 | Le remboursement est demandé à la brique Paiement, qui le fait valider par une personne habilitée (PAI-RAP-03). | OBLIGATOIRE |
| DEM-ANN-07 | Un mandataire n'annule une demande que si son mandat le prévoit ; la personne concernée est toujours prévenue. | OBLIGATOIRE |
| DEM-ANN-08 | Une annulation n'empêche pas de déposer une nouvelle demande. | OBLIGATOIRE |

## 6.8 Recours contre une décision

Le recours décrit ici est un réexamen par l'administration. Il ne remplace pas le recours devant le juge.

| Id | Exigence | Niveau |
|---|---|---|
| DEM-REC-01 | L'usager peut contester gratuitement une décision défavorable ou partielle, en ligne depuis le suivi de son dossier ou au guichet. | OBLIGATOIRE |
| DEM-REC-02 | Le recours est ouvert pendant [délai à confirmer avec un juriste] à compter de la notification de la décision. La date limite est affichée dans la décision et dans le suivi. | OBLIGATOIRE |
| DEM-REC-03 | L'usager explique ce qu'il conteste et peut ajouter des pièces. Il n'a pas à redéposer celles que le dossier contient déjà. | OBLIGATOIRE |
| DEM-REC-04 | Le recours est traité par un agent public qui n'a pas pris part à la première décision ; à défaut, par le supérieur hiérarchique de l'instructeur. | OBLIGATOIRE |
| DEM-REC-05 | L'usager reçoit un accusé avec la date de réponse attendue. La réponse est donnée sous [30] jours ; un dépassement alerte le responsable hiérarchique. | OBLIGATOIRE |
| DEM-REC-06 | La réponse maintient ou révise la première décision. Elle est motivée et prise par une personne, comme toute décision. | OBLIGATOIRE |
| DEM-REC-07 | Si la décision est révisée en faveur de l'usager, l'acte est délivré sans nouveaux frais. | OBLIGATOIRE |
| DEM-REC-08 | La réponse à un recours n'ouvre pas de second recours en ligne ; elle indique les autres voies, dont le juge. | OBLIGATOIRE |
| DEM-REC-09 | L'usager peut abandonner son recours tant qu'il n'a pas reçu de réponse ; la première décision reste alors valable. | OBLIGATOIRE |
| DEM-REC-10 | La première décision, le recours et la réponse restent au dossier et sont archivés avec lui. | OBLIGATOIRE |
