# 9. Flux internes

## 9.1 Dépôt en ligne

1. L'usager choisit une démarche au catalogue.
2. Il s'authentifie par TogoConnect au niveau exigé.
3. Le formulaire est prérempli ; l'usager complète et confirme.
4. La plateforme interroge les registres à la place des pièces.
5. L'usager paie les frais, s'il y en a.
6. Il reçoit un accusé et un numéro de dossier.

## 9.2 Instruction

1. Le dossier arrive chez l'instructeur avec le résultat des contrôles.
2. L'instructeur traite, ou demande un complément.
3. Il décide et signe ; un refus est motivé et indique la date limite pour contester.
4. Si la décision est favorable, l'acte est cacheté et remis à l'usager.
5. Le dossier est clos et versé à l'archivage. Après un refus ou une décision partielle, il reste ouvert jusqu'à la fin du délai de recours.

## 9.3 Dépôt par un agent IA

1. L'usager décrit son besoin à l'agent IA.
2. L'agent IA identifie la démarche et rassemble les informations.
3. L'usager relit et confirme.
4. L'agent IA dépose avec son jeton délégué.
5. Le dossier suit le flux 9.2.

## 9.4 Annulation d'une demande

1. L'usager ouvre son dossier et choisit « Annuler ma demande ».
2. La plateforme vérifie que la décision n'est pas signée.
3. Elle affiche les effets, dont le sort des frais.
4. L'usager confirme.
5. Le dossier passe au statut `clos`, motif `annulation` ; les tâches s'arrêtent et l'instructeur est prévenu.
6. Si les frais sont remboursables, la plateforme demande le remboursement à la brique Paiement.
7. L'usager reçoit un accusé.

## 9.5 Recours contre une décision

1. L'usager reçoit une décision défavorable, avec ses raisons et la date limite pour contester.
2. Il choisit « Contester la décision », explique pourquoi et ajoute, s'il le veut, des pièces.
3. Il reçoit un accusé avec la date de réponse attendue ; le dossier passe au statut `en_reexamen`.
4. La plateforme confie le recours à un agent public qui n'a pas pris la première décision.
5. Cet agent public réexamine tout le dossier.
6. Il maintient ou révise la décision, et donne ses raisons.
7. Si la décision est révisée, l'acte est délivré sans nouveaux frais.
8. L'usager est informé, y compris des autres voies de recours. Le dossier est clos et archivé.

## 9.6 Repérage des dossiers incomplets par un agent IA sans usager

1. L'administration responsable déclare la tâche de l'agent IA auprès de la brique Identité.
2. La nuit, l'agent IA obtient un jeton propre et parcourt les dossiers de cette administration.
3. Il dresse la liste des dossiers incomplets et prépare les demandes de complément.
4. Le matin, un instructeur relit et envoie celles qu'il valide.
