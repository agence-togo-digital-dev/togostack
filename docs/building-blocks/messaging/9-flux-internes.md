# 9. Flux internes

## 9.1 Notification d'un changement d'état

1. Le service demande l'envoi, avec le modèle et l'identifiant dérivé de son propre secteur.
2. La brique obtient de TogoConnect l'identifiant de la personne dans le secteur `notification`.
3. Elle lit les préférences de la personne.
4. Elle compose le message dans la langue choisie et en dépose une copie dans la boîte de réception.
5. Elle l'envoie sur le premier canal.
6. Sans remise sous [délai], elle essaie le suivant.
7. Elle rend compte au service avec la référence du message.
8. Après [durée], le système d'envoi efface le contenu et les coordonnées utilisées. La copie de la boîte reste.

## 9.2 Notification à valeur de preuve

1. L'usager a accepté ce mode de notification. Le service dépose le document dans sa boîte de réception.
2. La brique horodate la mise à disposition.
3. L'usager est averti par SMS, sans le contenu.
4. Il s'authentifie et lit le document ; la lecture est horodatée.
5. Sans lecture sous [15] jours, la notification est réputée faite [règle à confirmer en droit, voir 11.2].

## 9.3 Suppression par l'usager

1. L'usager ouvre sa boîte et choisit de supprimer un acte.
2. La brique lui rappelle qu'il peut d'abord le télécharger, et que l'administration qui l'a délivré peut en remettre une copie.
3. L'usager confirme ; l'acte passe à la corbeille.
4. Pendant [30] jours, il peut le récupérer.
5. L'acte est ensuite effacé. La preuve de notification, s'il y en a une, est conservée sans le document.

## 9.4 Message à une entreprise

1. Le service désigne l'entreprise par son identifiant au registre des entreprises.
2. La brique dépose le message dans la boîte de l'entreprise et prévient sur les coordonnées déclarées par son représentant.
3. Le représentant s'authentifie par TogoConnect ; son mandat est vérifié.
4. Il lit le message et peut répondre.
5. À la fin de son mandat, il n'a plus accès à la boîte ; le nouveau représentant en retrouve le contenu.
