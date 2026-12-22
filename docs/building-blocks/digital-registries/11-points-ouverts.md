# 11. Points ouverts

## 11.1 Décisions arrêtées

| Sujet | Décision | Date |
|---|---|---|
| Découpage des briques de données | Registres et référentiels forme une brique distincte du catalogue, du lac et du décisionnel | Avant le 20 décembre 2026 |
| Registres sectoriels | Hébergés dans les espaces sécurisés sectoriels | Avant le 20 décembre 2026 |
| Régulateur | L'ATD est le régulateur de la TOGOSTACK | 14 décembre 2026 |
| Découverte | Un service peut trouver un registre et savoir ce qu'il offre | 19 décembre 2026 |
| Réponse limitée | Un registre ne renvoie pas tout l'enregistrement à qui l'interroge | 19 décembre 2026 |
| Attestations vérifiables | Décrites, mais facultatives : aucun registre n'est tenu d'en délivrer | 22 décembre 2026 |

## 11.2 Points à vérifier sur l'existant

| Point | Auprès de | Chapitres concernés |
|---|---|---|
| Recensement des registres existants, de leur teneur et de leur état | ATD, ministères | 2.4 |
| Référentiel territorial en vigueur et son teneur | Administration territoriale, INSEED | 2.4, 6.4 |
| Registres déjà raccordés au RSIA | Cellule RSIA | 6 |
| Mécanisme d'événements du RSIA | CDA | 6.11 |
| Durée de conservation des enregistrements clos, au regard de la loi n° 2019-014 | IPDCP | 6.1 |
| Teneur du registre des entreprises et identifiant qui fait foi | CFE, OTR | 2.4, 6.11 |
| Capacité de TogoConnect à autoriser la délivrance d'attestations | ATD | 6.12 |
| Adresses de publication des schémas et des interfaces | ATD | 7, 8 |

## 11.3 Valeurs à fixer

| Valeur | Par |
|---|---|
| Liste initiale des registres de référence | ATD, régulateur |
| Teneurs et état des registres et référentiels du chapitre 2.4 | ATD, ministères concernés |
| Délai de réponse à une rectification | IPDCP |
| Disponibilité cible d'un registre, [99,5 %] | ATD, teneurs |
| Limite de vérifications par personne | IPDCP, ANCy |
| Durée de présentation d'un événement sans accusé de réception, [7] jours | ATD, CDA |
| Préavis de mise à jour d'un référentiel, [30] jours | ATD |
| Instance qui adopte la fiche | [instance à désigner] |

## 11.4 Propositions de la version 0.2, à valider

Ces choix n'ont pas encore été arbitrés.

| Sujet | Proposition | À valider par |
|---|---|---|
| Coordination de la brique | L'ATD tient la liste des registres et publie les référentiels communs | ATD |
| Cinq niveaux de réponse | `existence`, `verification`, `question`, `champs`, `complet` ; le dernier exige un texte | ATD, IPDCP |
| Recherche d'une personne | Aucune liste d'homonymes n'est montrée à l'agent public | IPDCP, teneurs |
| Référence propre à chaque consommateur | Deux administrations ne peuvent pas croiser leurs fichiers à partir des références reçues | IPDCP |
| Agents IA sans usager | Lecture limitée à la tâche déclarée ; niveau `champs` sur autorisation expresse | ATD, IPDCP |
| Attestations vérifiables | Normes OpenID4VCI, OpenID4VP et SD-JWT VC recommandées aux registres qui choisissent d'en délivrer | ATD, ANCy |
