# 11. Points ouverts

## 11.1 Décisions arrêtées

| Sujet | Décision | Date |
|---|---|---|
| Régulateur | L'ATD est le régulateur de la TOGOSTACK | 14 décembre 2026 |
| Conservation des messages | Le système d'envoi efface le contenu et le numéro après la durée fixée, et garde la preuve de remise. La boîte de réception garde les messages et les actes ; l'usager choisit de les supprimer | 22 décembre 2026 |
| Correspondance entre secteurs | TogoConnect traduit l'identifiant pour les seules briques autorisées, avec une trace | 22 décembre 2026 |

## 11.2 Points à vérifier sur l'existant

| Point | Auprès de | Chapitres concernés |
|---|---|---|
| Passerelles SMS et numéros courts déjà utilisés par l'administration | ATD, opérateurs | 2, 8 |
| Possibilité de réserver des noms d'expéditeurs à l'État | Autorité de régulation | 4.5 |
| Qualité de la synthèse vocale en éwé et en kabiyè | ATD, Togo AI Lab | 4.3 |
| Valeur juridique d'une notification électronique | Ministère de la Justice | 6.3, 9.2 |
| Place de la notification à valeur de preuve face au recommandé électronique du décret n° 2018-062/PR. Après 15 jours sans remise, son article 81 prévoit un accusé de non-délivrance, alors que le flux 9.2 considère la notification comme faite | Ministère de la Justice, ARCEP | 6.3, 9.2 |
| Moyen, pour la brique Identité, de transmettre le numéro vérifié d'un usager qui n'a rien réglé ; la fiche Identité 0.5 ne le décrit pas | ATD, ANID | 6.2, 8.2 |
| Sort de la boîte de réception après le décès de l'usager ou la fin d'une entreprise | IPDCP, ministère de la Justice | 6.7 |
| Capacité des terminaux et des opérateurs à afficher les lettres de l'éwé et du kabiyè | ATD, opérateurs | 6.6 |
| Adresses de publication des schémas et des interfaces | ATD | 7, 8 |

## 11.3 Valeurs à fixer

| Valeur | Par |
|---|---|
| Durée avant effacement dans le système d'envoi | ATD, après avis de l'IPDCP |
| Durée de conservation du suivi de remise et des preuves | ATD, après avis de l'IPDCP |
| Durée pendant laquelle un élément supprimé reste récupérable, [30] jours | ATD, IPDCP |
| Délai de repli vers le canal suivant | ATD |
| Délai après lequel une notification est réputée faite, [15] jours | Ministère de la Justice |
| Disponibilité cible, [99,5 %], et remise d'un message prioritaire, [1] minute | ATD |
| Longueur d'un modèle court, [160] ou [70] caractères ; durée de représentation, [72] heures | ATD, opérateurs |
| Plafond de messages par usager, [n] par jour | ATD |
| Campagnes d'information générale : dans la brique ou non | [à trancher] par l'ATD |
| Instance qui adopte la fiche | [instance à désigner] |
| Prise en charge du coût des SMS | [instance à désigner] |

## 11.4 Propositions de la version 0.2, à valider

Ces choix n'ont pas encore été arbitrés.

| Sujet | Proposition | À valider par |
|---|---|---|
| Corbeille | Un élément supprimé par l'usager reste récupérable pendant [30] jours | ATD, IPDCP |
| Accord pour la preuve en ligne | Une notification à valeur de preuve n'est faite en ligne qu'à l'usager qui l'a accepté | ATD, ministère de la Justice |
| Boîte des personnes morales | Une boîte par entreprise, ouverte par son représentant avec un mandat | ATD |
| Secteur propre à la brique | `notification` forme un secteur à part, comme proposé dans la fiche Identité | ATD, IPDCP |
| Numéro par défaut | Celui de TogoConnect, sinon celui que le service émetteur a vérifié | ATD |
