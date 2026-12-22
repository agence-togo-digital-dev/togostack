# Processus de spécification

`togostack-processus` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Le processus de spécification dit comment une spécification de la TOGOSTACK naît, est rédigée, relue, testée, publiée, puis dépréciée et retirée. Pour n'importe quelle spécification, il dit où elle en est, ce qu'il lui manque pour avancer et qui en décide.

Une spécification passe par six états. Seul l'état « Publiée » rend une version opposable aux projets et aux marchés publics, par l'acte de publication signé par le régulateur.

| État | Ce qui s'y passe | Qui décide d'y entrer |
|---|---|---|
| Proposition | Un besoin de spécification, ou d'évolution d'une spécification, est déposé | Tout contributeur, par dépôt libre |
| Projet | Le groupe de travail rédige des versions de travail | Le comité d'architecture, en acceptant la proposition |
| Candidate | Le texte est complet, relu, testé sur la GovTech Sandbox ou sur un pilote | Le comité d'architecture |
| Publiée | La version s'impose à partir de sa date d'effet | Le régulateur, par l'acte de publication |
| Dépréciée | Une version plus récente la remplace ; elle reste valable jusqu'à sa date de fin | Le régulateur |
| Retirée | Elle ne peut plus fonder une conformité | Le régulateur |

Le processus apporte trois garanties. Une version publiée n'est jamais modifiée : tout changement produit une nouvelle version. Aucun texte ne devient opposable sans avoir été relu par les institutions concernées et éprouvé sur un système réel. Aucune version majeure ne casse les systèmes en place sans préavis : la précédente reste servie au moins douze mois.

## Objet et état

Ce document fixe le cycle de vie des spécifications de la TOGOSTACK : les états, les passages de l'un à l'autre, la revue, la numérotation des versions et les règles de compatibilité. Il développe la section 1.3 du cadre de spécification et applique la charte de gouvernance (A2), qui désigne les instances.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-processus` |
| Livrable | A3 du catalogue, Processus de spécification |
| Version | 1.0.0 |
| État | Publiée |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Le processus s'applique à tous les types de spécification définis par le cadre de spécification (B4, § 1.1) : cadre, exigences transversales, briques, extensions sectorielles et cas d'usage. Les autres livrables du catalogue qui créent des obligations, comme la charte de gouvernance (A2), le suivent aussi. Les guides et supports qui n'en créent aucune sont validés par l'instance que désigne la charte.

Les obligations sont numérotées PRO et écrites comme les exigences du cadre : un niveau (DOIT, NE DOIT PAS, DEVRAIT, PEUT), un énoncé en une phrase qui reprend ce mot-clé en capitales, un mode de vérification (Test, Revue ou Audit) et une origine (GovStack, cadre de spécification, charte de gouvernance, catalogue des livrables, ou « Nouveau » pour une règle propre à la TOGOSTACK). Chaque section se termine par ses règles.

## Principes du processus

### Constats et besoins

Les spécifications de la TOGOSTACK vont devenir des obligations : il faut pouvoir dire, pour chacune, d'où elle vient, qui l'a validée et depuis quand elle s'impose.

| Constat | Besoin |
|---|---|
| Une spécification publiée sera citée dans des marchés publics, des avis conformes et des certifications | Désigner sans ambiguïté la version qui s'impose, et la figer |
| Plusieurs mains rédigent : groupes de travail, ministères, opérateurs, éditeurs | Une source unique, et une trace de chaque changement et de chaque commentaire |
| GovStack fixe la numérotation des versions, mais ne définit ni états ni publication par une autorité | Un cycle propre à la TOGOSTACK, compatible avec la numérotation de GovStack |
| Les systèmes déjà en production ne peuvent pas changer du jour au lendemain | Des règles de compatibilité, et un préavis avant toute rupture |
| Une faille de sécurité n'attend pas la séance du comité | Une voie d'urgence, encadrée et confirmée ensuite |
| Les premières spécifications, comme le cadre ou la brique Identité et délégation, ont été écrites avant que les instances existent | Une règle de reprise pour les faire entrer dans le cycle |

### Quatre principes

Quatre principes guident toutes les règles du processus.

| Principe | Ce qu'il implique |
|---|---|
| Une source unique | Le texte de référence de toute spécification est celui du dépôt de référence (G1) ; le portail et les documents imprimés en sont tirés. |
| Une version publiée ne change plus | Une fois publiée, une version n'est jamais modifiée ; toute correction, même d'une coquille, produit une nouvelle version. |
| Pas de rupture sans préavis | Un changement qui casse une intégration est annoncé, expliqué par une note de migration, et laisse aux systèmes en place le temps de suivre. |
| Tout est tracé | Chaque proposition, commentaire, réponse et décision est écrit, daté et public, sauf les exceptions motivées que prévoit la charte (A2, § 6). |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRO-01 | DOIT | Le texte de référence d'une spécification DOIT être celui du dépôt de référence (G1) ; toute autre forme en est tirée. | Revue | Catalogue |
| PRO-02 | NE DOIT PAS | Une version publiée NE DOIT PAS être modifiée ; tout changement produit une nouvelle version. | Audit | Nouveau |
| PRO-03 | DOIT | Chaque page d'une spécification, en ligne ou imprimée, DOIT porter en tête son état et sa version. | Revue | Nouveau |

## Le cycle de vie

### Les six états

Un état s'attache à une version, pas à une spécification : une même spécification peut avoir une version publiée et, en parallèle, sa version suivante en projet.

| État | Sens | Numéro de version | Opposable |
|---|---|---|---|
| Proposition | Un besoin est décrit ; aucun texte n'est encore rédigé | Aucun | Non |
| Projet | Le groupe de travail rédige ; le texte change d'une version de travail à l'autre | 0.x.y pour une première rédaction ; numéro visé suivi de « -projet.n » pour une évolution | Non |
| Candidate | Le texte est complet, relu et testé ; il n'attend plus que sa publication | Numéro visé suivi de « -candidate.n » | Non |
| Publiée | La version est citée par l'acte de publication et s'impose à partir de sa date d'effet | 1.0.0 ou supérieur | Oui |
| Dépréciée | Une version plus récente la remplace ; elle reste valable jusqu'à une date de fin annoncée | Inchangé | Oui, jusqu'à sa date de fin |
| Retirée | Elle ne peut plus fonder une conformité ; elle reste consultable dans les archives | Inchangé | Non |

Par exemple, la brique Identité et délégation est aujourd'hui en version de travail 0.1.0, à l'état Projet. Une fois la 1.0.0 publiée, une évolution compatible serait rédigée sous les numéros 1.1.0-projet.1, 1.1.0-projet.2, puis 1.1.0-candidate.1, pendant que la 1.0.0 reste publiée et seule opposable.

### Schéma du cycle

![Cycle de vie d'une spécification TOGOSTACK](assets/a3-lifecycle.png)

Le schéma montre les six états, les passages ordinaires de gauche à droite, et les retours ou sorties possibles.

| Mouvement | Règle |
|---|---|
| En avant | Le comité d'architecture accepte une proposition, puis déclare un texte Candidate ; le régulateur publie, déprécie et retire. |
| Renvoi en projet | Le comité renvoie une Candidate en Projet quand le test ou une revue révèle un défaut qui oblige à réécrire une exigence. |
| Nouvelle version | Une version publiée ne change pas : son évolution ouvre un nouveau cycle, de la proposition à la publication, pour la version suivante. |
| Sorties | Une proposition refusée ou un projet abandonné est classé sans suite par le comité ; une version publiée peut être retirée avant sa date de fin si elle présente un défaut grave. |

### Les passages d'un état à l'autre

Chaque passage a des conditions vérifiables, des pièces à fournir et une seule instance qui en décide, celle que désigne la charte de gouvernance (A2, § 3.1).

| Passage | Conditions et pièces | Qui demande | Qui décide |
|---|---|---|---|
| Dépôt → Proposition | Une proposition de spécification décrit le besoin, le périmètre, les briques touchées, l'équivalent GovStack s'il existe et les systèmes en place concernés ; le secrétariat vérifie qu'elle est complète | Tout contributeur | Dépôt libre |
| Proposition → Projet | La proposition ne fait pas double emploi ; le comité fixe le mandat, l'échéance et le groupe de travail, et désigne le rapporteur | Le secrétariat, qui l'inscrit à l'ordre du jour | Le comité d'architecture |
| Proposition ou Projet → classé sans suite | Le besoin est déjà couvert, sort du champ de la TOGOSTACK, a disparu, ou le groupe ne peut aboutir ; la décision est motivée | Le secrétariat ou le rapporteur | Le comité d'architecture |
| Projet → Candidate | Le texte suit le gabarit ; les revues sont faites et chaque commentaire a sa réponse ; chaque exigence DOIT ou NE DOIT PAS est reliée à un test ; un rapport de test sur la GovTech Sandbox ou un pilote est joint ; la note de migration aussi, pour une version majeure | Le groupe de travail, par son rapporteur | Le comité d'architecture |
| Candidate → Projet | Le test ou une revue a révélé un défaut qui oblige à modifier une exigence ; le comité dit ce qui est à reprendre | Le rapporteur, la cellule de conformité ou un membre du comité | Le comité d'architecture |
| Candidate → Publiée | Les avis de l'Agence nationale de la cybersécurité (ANCy), de l'Agence nationale d'identification (ANID) ou de l'Instance de protection des données à caractère personnel (IPDCP) sont rendus quand le texte touche à leur domaine ; les notes de version sont prêtes ; le comité recommande une date d'effet et les vagues d'application | Le comité d'architecture | Le régulateur, par l'acte de publication |
| Publiée → Dépréciée | Une version plus récente est publiée ; la date de fin est fixée par le même acte | Le comité d'architecture | Le régulateur |
| Dépréciée → Retirée | La date de fin est atteinte | Le secrétariat | Le régulateur, qui le constate dans l'acte suivant |
| Publiée ou Dépréciée → Retirée, par anticipation | Un défaut grave est constaté : faille de sécurité sans correctif possible, contradiction avec la loi, exigence impossible à respecter ; des mesures transitoires sont fixées | Le comité ou la cellule de conformité | Le régulateur |

### Les délais

Les délais sont courts là où l'attente bloquerait les projets, et longs là où un système en place a besoin de temps pour s'adapter.

| Étape | Délai |
|---|---|
| Examen d'une proposition complète | Au plus tard à la deuxième séance du comité qui suit son dépôt |
| Version corrective | Revue de forme seule ; publication avec l'acte suivant |
| Avis de l'ANCy, de l'ANID ou de l'IPDCP | Demandé dès que le texte est complet, pour être rendu avant l'état Candidate |
| Entre l'acte de publication et la date d'effet | Fixé par l'acte, le temps d'informer les administrations et les acheteurs publics |
| Maintien d'une version majeure dépréciée | Douze mois au moins après la publication de la suivante |
| Correctif de sécurité urgent | Sans attendre le comité, qui le confirme à sa séance suivante |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRO-04 | DOIT | Chaque passage d'un état à un autre DOIT être décidé par l'instance que désigne la charte de gouvernance (A2) et inscrit au registre des décisions (A7). | Revue | Charte |
| PRO-05 | DOIT | Une proposition complète DOIT être examinée par le comité au plus tard à la deuxième séance qui suit son dépôt. | Revue | Nouveau |
| PRO-06 | DOIT | Une proposition refusée ou un projet abandonné DOIT être classé sans suite par une décision motivée. | Revue | Nouveau |
| PRO-07 | NE DOIT PAS | Le comité NE DOIT PAS déclarer un texte Candidate tant qu'un commentaire des revues n'est pas inscrit au registre avec sa réponse. | Revue | Charte |
| PRO-08 | NE DOIT PAS | Le comité NE DOIT PAS déclarer un texte Candidate sans un rapport de test sur la GovTech Sandbox ou sur un pilote. | Revue | Cadre ; charte (GOV-10) |

## La revue

### Qui relit

Un texte est relu sous six angles avant sa publication, chaque fois par une équipe qui ne l'a pas écrit.

| Revue | Qui | Quand | Ce qu'elle vérifie |
|---|---|---|---|
| Revue de forme | Le secrétariat | À chaque version de travail | Le gabarit (cadre, § 1.4), les identifiants, aucun produit hors de la section 12, aucun doublon avec les exigences transversales, les termes renvoyés au glossaire (A5) |
| Revue par les pairs | Les groupes de travail des briques voisines | Pendant la rédaction | La cohérence des interfaces et des dépendances |
| Revue de testabilité | La cellule de conformité | Avant l'état Candidate | Chaque exigence est vérifiable ; chaque exigence DOIT ou NE DOIT PAS est reliée à un test ou à une preuve |
| Revues spécialisées | L'ANCy pour la sécurité, l'ANID pour l'identité fondamentale, l'IPDCP pour les données personnelles | Dès que le texte est complet | Le respect des règles et des lois qu'elles font appliquer ; l'IPDCP rend un avis sans voter |
| Épreuve | L'opérateur de la GovTech Sandbox ou du pilote | Avant l'état Candidate | Le texte fonctionne sur un système réel ; un rapport de test est produit |
| Revue d'architecture | Le comité d'architecture | Avant les états Candidate et Publiée | La cohérence avec l'ensemble de la TOGOSTACK |

### Le traitement des commentaires

Chaque commentaire issu d'une revue reçoit une réponse écrite, inscrite au registre des commentaires de la version ; c'est ce registre que le comité examine avant de déclarer un texte Candidate.

Le registre des commentaires compte une ligne par commentaire : numéro, revue et institution d'origine, passage visé, commentaire, réponse du groupe de travail et suite donnée.

| Suite donnée | Ce qu'elle veut dire |
|---|---|
| Accepté | Le texte est modifié comme demandé |
| Accepté en partie | Le texte est modifié autrement ; la réponse dit comment et pourquoi |
| Refusé | Le texte est maintenu ; la réponse donne le motif |
| Reporté | La demande est fondée mais vise une version ultérieure ; elle est versée comme proposition |
| Hors champ | La demande relève d'un autre texte ; elle est transmise à son groupe de travail |

Un auteur qui conteste la réponse peut porter le désaccord devant le comité, selon les niveaux d'arbitrage de la charte (A2, § 5.1).

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRO-09 | DOIT | Chaque commentaire DOIT être inscrit au registre des commentaires de la version, avec sa réponse et la suite donnée. | Revue | Charte (GOV-20) |
| PRO-10 | DOIT | La cellule de conformité DOIT confirmer, avant l'état Candidate, que chaque exigence obligatoire est reliée à un test ou à une preuve. | Revue | Cadre |
| PRO-11 | DOIT | Un texte qui touche à la sécurité, à l'identité fondamentale ou aux données personnelles DOIT être soumis à l'ANCy, à l'ANID ou à l'IPDCP dès qu'il est complet. | Revue | Charte (GOV-11) |

## Les versions

### La numérotation

La numérotation est celle de GovStack, reprise par le cadre de spécification (§ 1.3) : majeur, mineur, correctif. Le chiffre qui change dit à chaque utilisateur s'il a quelque chose à faire.

| Chiffre | Quand il change | Ce que fait un système en place |
|---|---|---|
| Majeur | Le changement peut casser une intégration : exigence DOIT ou NE DOIT PAS ajoutée, retirée ou réécrite, interface modifiée, modèle de données à migrer | Il lit la note de migration et se met à niveau avant la date de fin de la version précédente |
| Mineur | Ajout compatible : exigence DEVRAIT ou PEUT, valeur supplémentaire, précision | Rien : une installation conforme le reste |
| Correctif | Correction sans effet visible : coquille, référence mise à jour, exemple aligné | Rien |

Une exigence n'a pas de version propre : si elle change, toute la spécification change de version. Quand on hésite entre deux chiffres, on retient le plus élevé.

### Exemples tirés de la brique Identité et délégation

Les mêmes règles, appliquées à des changements plausibles de la brique Identité et délégation.

| Changement | Exemple | Version |
|---|---|---|
| Corriger une référence | Mettre à jour la référence d'une norme citée, sans changer ce que l'exigence demande | 1.0.0 → 1.0.1 |
| Ajouter une recommandation | Traiter la représentation d'une personne par une autre (parent, mandataire d'une entreprise), que la version de travail actuelle exclut, par des exigences DEVRAIT | 1.0.1 → 1.1.0 |
| Ajouter une valeur | Ajouter un niveau de garantie de l'authentification, sans retirer les autres | 1.1.0 → 1.2.0 |
| Rendre une recommandation obligatoire | Passer au niveau DOIT les exigences sur la représentation | 1.2.0 → 2.0.0 |
| Modifier une interface | Changer le contenu du jeton délégué qui nomme l'agent IA et l'usager (FR-14) | 1.2.0 → 2.0.0 |

### Les versions de travail

Les versions de travail se distinguent des versions publiées par leur numéro, pour qu'aucune ne puisse être citée par erreur dans un marché.

| Cas | Numérotation |
|---|---|
| Première rédaction | Les versions de projet sont numérotées 0.1.0, 0.2.0, et ainsi de suite ; la première version publiée est la 1.0.0. |
| Évolution | Le numéro visé est suivi du suffixe « -projet.n », puis « -candidate.n » : 2.0.0-projet.3, puis 2.0.0-candidate.1. |
| Publication | Le suffixe tombe à la publication ; le texte publié est identique à la dernière Candidate. |

### La note de migration

Toute version majeure est publiée avec une note de migration, comme le prévoit GovStack.

| Rubrique | Contenu |
|---|---|
| Ce qui change | Les changements cassants, exigence par exigence |
| Qui est touché | Les briques, les systèmes en production et les logiciels certifiés concernés, d'après l'état des lieux de l'existant (A8) et le catalogue des logiciels conformes (F9) |
| Comment migrer | Les étapes, les outils fournis, les tests à repasser |
| Coexistence | Combien de temps l'ancienne et la nouvelle version cohabitent, et comment les deux restent servies |
| Calendrier | Date d'effet de la nouvelle version, date de fin de l'ancienne, vagues d'application des nouvelles exigences |

### Les notes de version et les dépendances

Chaque version publiée a ses notes de version, reprises dans les notes de version et la feuille de route de la TOGOSTACK (A6) : ce qui change, pourquoi, et quel chiffre a bougé.

Une spécification déclare la version exacte de chaque spécification dont elle dépend ou qu'elle étend, comme la brique Identité et délégation déclare les exigences transversales qu'elle hérite. Quand l'une d'elles change de version majeure, chaque groupe de travail concerné examine sa propre spécification et propose, si besoin, une nouvelle version ; GovStack suit la même règle.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRO-12 | DOIT | Le chiffre de version qui change DOIT être choisi selon les règles du cadre de spécification ; en cas de doute, le plus élevé est retenu. | Revue | Cadre |
| PRO-13 | DOIT | Une version de travail DOIT porter un numéro 0.x.y, ou un suffixe « -projet.n » ou « -candidate.n ». | Test | Nouveau |
| PRO-14 | DOIT | Toute version majeure DOIT être publiée avec une note de migration. | Revue | GovStack ; cadre |
| PRO-15 | DOIT | Une spécification DOIT déclarer la version exacte de chaque spécification dont elle dépend ou qu'elle étend. | Revue | GovStack |
| PRO-16 | DOIT | Chaque version publiée DOIT avoir ses notes de version. | Revue | Catalogue |

## Compatibilité et opposabilité

### La coexistence des versions

Quand une version majeure est publiée, la précédente devient Dépréciée et reste servie au moins douze mois, durée retenue pour l'exigence ARC-05 des exigences transversales (B5).

| Point | Règle |
|---|---|
| Les interfaces | Une brique continue de servir l'interface de la version majeure précédente jusqu'à sa date de fin, en même temps que la nouvelle. |
| La conformité | Jusqu'à la même date, un système reste conforme s'il respecte la version dépréciée. |
| La durée | L'acte de publication fixe la date de fin ; il peut aller au-delà de douze mois quand la migration est lourde, jamais en deçà, sauf retrait pour défaut grave. |
| Les versions mineures et correctives | Elles remplacent la précédente de la même lignée, qui devient Dépréciée ; comme une installation conforme le reste, sa date de fin peut être proche, et un avis rendu sur elle reste valable. |

### Les vagues d'application

Les vagues V0, V1 et V2 du cadre (§ 1.2) se comptent à partir de la date d'effet de la version qui a introduit l'exigence ; une nouvelle version ne remet pas les compteurs à zéro.

- Une exigence inchangée garde sa vague et son échéance d'une version à l'autre.

- Une exigence nouvelle ou durcie reçoit sa propre vague, fixée par l'acte qui publie la version ; pour un système nouveau, elle s'applique dès sa mise en service.

- Pour un système en production, l'échéance qui compte est celle de sa trajectoire, fixée par la politique de mise en conformité de l'existant (F11).

### L'acte de publication

Seul l'acte de publication (H2) rend une version opposable ; le décret ne cite aucune version, et les spécifications évoluent donc sans qu'il faille le modifier.

L'acte est signé par le directeur général de l'Agence Togo Digital (ATD), sur recommandation du comité d'architecture. Il indique :

- les identifiants et les numéros des versions publiées ;

- leur date d'effet ;

- la vague d'application des exigences nouvelles ou durcies ;

- les versions dépréciées et leur date de fin ;

- les versions retirées et, s'il y a lieu, les mesures transitoires.

L'acte est publié par la voie officielle et sur le portail, avec un lien vers le texte exact de chaque version dans le dépôt de référence. Les actes successifs forment la liste à jour des versions opposables.

### Marchés, avis et certifications en cours

Une dépréciation ne remet pas en cause ce qui a été engagé de bonne foi sur la version précédente ; elle fixe l'horizon de la mise à niveau.

| Situation | Règle |
|---|---|
| Marché en cours de passation | Le marché reste fondé sur la version citée dans le dossier de consultation ; l'acheteur peut prévoir la migration dans le contrat |
| Nouveau dossier de consultation | Il cite la dernière version publiée ; une version dépréciée ne peut être citée que pour étendre un système existant, en le motivant |
| Marché en exécution | Le titulaire livre selon la version du contrat ; la migration vers la nouvelle version fait l'objet d'un avenant ou d'un marché distinct |
| Avis conforme déjà rendu | Il reste valable jusqu'à la date de fin de la version sur laquelle il porte ; au-delà, le système suit sa trajectoire de mise en conformité (F11) |
| Logiciel certifié, inscrit au catalogue (F9) | La certification reste valable jusqu'à la date de fin ; elle se renouvelle sur la nouvelle version |
| Retrait anticipé pour défaut grave | L'acte fixe des mesures transitoires ; les avis et certifications fondés sur la version retirée sont réexaminés en priorité |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRO-17 | DOIT | Une version majeure dépréciée DOIT rester valable et servie au moins douze mois après la publication de la version qui la remplace, sauf retrait pour défaut grave. | Audit | Cadre (ARC-05) |
| PRO-18 | NE DOIT PAS | Une version NE DOIT PAS devenir opposable autrement que par l'acte de publication, qui fixe sa date d'effet. | Revue | Charte (GOV-09) |
| PRO-19 | DOIT | L'acte de publication DOIT fixer la date de fin de toute version qu'il déprécie. | Revue | Nouveau |
| PRO-20 | NE DOIT PAS | Une nouvelle version NE DOIT PAS modifier l'échéance d'une exigence restée inchangée. | Revue | Nouveau |
| PRO-21 | DOIT | Un nouveau dossier de consultation DOIT citer la dernière version publiée, sauf extension motivée d'un système existant. | Audit | Nouveau |

## Cas particuliers

### Le correctif de sécurité urgent

Une faille grave se corrige sans attendre la séance du comité ; la décision est confirmée ensuite, et le détail reste confidentiel jusqu'à ce que les systèmes soient corrigés.

| Étape | Ce qui est fait | Qui |
|---|---|---|
| 1. Signalement | La faille est signalée au secrétariat ou à l'ANCy, par une voie confidentielle | Toute personne, tout opérateur |
| 2. Qualification | La gravité est évaluée ; si elle le justifie, la voie d'urgence est ouverte | L'ANCy, avec le rapporteur de la spécification |
| 3. Rédaction | La nouvelle version est rédigée et testée sur la GovTech Sandbox, sans attendre les revues ordinaires | Un groupe de travail restreint, avec l'ANCy |
| 4. Publication | La version est publiée par un acte, avec sa date d'effet ; les opérateurs et les administrations touchées sont prévenus directement | Le régulateur |
| 5. Confirmation | Le comité confirme la décision à sa séance suivante, ou demande une nouvelle version | Le comité d'architecture |
| 6. Divulgation | Le détail de la faille est publié une fois les systèmes corrigés | Le secrétariat, avec l'ANCy |

Le correctif reçoit le chiffre que mérite le changement : le plus souvent un correctif ou une version mineure, une version majeure si une interface change. Le délai d'application est celui que fixe l'exigence SEC-10 des exigences transversales (B5) pour la classe de service de la brique.

### L'extension sectorielle rédigée par un ministère

Une extension sectorielle suit le même cycle qu'une brique ; le ministère chef de file du secteur la propose et la rédige, le régulateur la publie.

Par exemple, pour l'extension agricole, le ministère chargé de l'agriculture dépose la proposition et fournit le rapporteur du groupe de travail sectoriel ; l'Institut togolais de recherche agronomique (ITRA) est consulté en plus des revues ordinaires, et l'extension cite chaque exigence transversale qu'elle durcit, par exemple sur la conservation des données des exploitations des Savanes.

| Étape | Règle |
|---|---|
| Proposition | Le ministère dépose la proposition ; le comité crée un groupe de travail sectoriel, dont le rapporteur vient du ministère. |
| Contenu | L'extension durcit ou complète les exigences transversales, ou les remplace quand leur portée le permet (cadre, § 1.2) ; elle cite chaque exigence qu'elle touche. |
| Revue | Les autorités du secteur sont consultées en plus des revues ordinaires ; le comité vérifie que l'extension ne touche à aucune exigence intangible. |
| Publication | Le comité valide, le régulateur rend un avis conforme puis publie l'extension par l'acte de publication (A2, § 3.3). |
| Versions | L'extension a ses propres versions, et déclare celles des spécifications qu'elle étend. |

### La reprise d'une spécification GovStack

Quand une brique a un équivalent GovStack, la proposition dit si la TOGOSTACK l'adopte avec un complément togolais ou la réécrit ; le comité tranche en acceptant la proposition.

| Point | Règle |
|---|---|
| Version figée | La spécification togolaise cite la version exacte de la spécification GovStack qu'elle reprend ; une nouvelle version de GovStack ne s'applique pas d'elle-même. |
| Complément seul | Le complément ne contient que ce qui diffère : exigences ajoutées ou durcies, exigences déclarées SANS OBJET avec leur motif, et les sections propres à la TOGOSTACK, comme l'interface pour les agents IA, les variantes par profil et l'implémentation de référence. |
| Texte de référence | Le texte opposable est le texte français publié par la TOGOSTACK ; la spécification GovStack est citée comme source, dans le respect de sa licence (H6). |
| Suivi | Quand GovStack publie une nouvelle version, le groupe de travail l'examine et propose, si elle est utile, une nouvelle version togolaise. |

### Les spécifications rédigées avant le processus

Le cadre de spécification, la brique Identité et délégation et la brique Médiateur d'échange ont été rédigés avant que les instances existent ; ils entrent dans le cycle à l'état Projet, sans repasser par l'état Proposition.

À sa première séance, le comité les enregistre comme propositions acceptées, crée leurs groupes de travail et désigne leurs rapporteurs. Leur version actuelle devient leur première version de projet ; tout le reste du cycle s'applique.

### Le renommage, la fusion et la scission

Un identifiant n'est jamais réutilisé (cadre, § 1.1). Une spécification renommée, fusionnée avec une autre ou scindée reçoit un nouvel identifiant ; l'ancienne est dépréciée puis retirée selon les règles ordinaires, et ses notes de version renvoient à celle qui la remplace.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRO-22 | DOIT | Un correctif de sécurité publié en urgence DOIT être testé sur la GovTech Sandbox avant sa publication, puis confirmé par le comité à sa séance suivante. | Revue | Charte (GOV-13) |
| PRO-23 | NE DOIT PAS | Le détail d'une faille corrigée en urgence NE DOIT PAS être publié avant la correction des systèmes touchés. | Audit | Charte |
| PRO-24 | DOIT | Une spécification reprise de GovStack DOIT citer la version exacte de la spécification GovStack qu'elle complète. | Revue | GovStack |
| PRO-25 | DOIT | Une extension sectorielle DOIT citer chaque exigence transversale qu'elle durcit, complète ou remplace. | Revue | Cadre |
| PRO-26 | NE DOIT PAS | Un identifiant retiré NE DOIT PAS être attribué à une autre spécification. | Revue | Cadre |

## Un exemple suivi : la brique Identité et délégation

La brique Identité et délégation existe en version de travail 0.1.0 ; voici le chemin qui la mène à sa version 1.0.0 publiée, puis à ses évolutions.

| Étape | Ce qui se passe | Version | État |
|---|---|---|---|
| 1. Reprise | À sa première séance, le comité enregistre la brique, crée le groupe de travail Identité et désigne un rapporteur dans l'équipe qui exploitera l'implémentation de référence | 0.1.0 | Projet |
| 2. Rédaction | Le groupe de travail règle avec l'ANID le lien avec l'identité fondamentale, et décide comment s'authentifient les citoyens qui n'ont pas d'identité numérique | 0.2.0, 0.3.0 | Projet |
| 3. Revues de forme et de testabilité | Le secrétariat vérifie le gabarit ; la cellule de conformité vérifie que chaque exigence DOIT ou NE DOIT PAS a son test dans la suite de tests de la brique (F2) | 0.4.0 | Projet |
| 4. Revues spécialisées | Avis demandés à l'ANID, à l'ANCy et à l'IPDCP ; revue par les groupes de travail des briques voisines ; chaque commentaire reçoit sa réponse au registre | 0.5.0 | Projet |
| 5. Épreuve | Test sur la GovTech Sandbox, dont la délégation d'un usager à un agent IA. Si une exigence se révèle intenable, par exemple parce qu'une fonction de l'implémentation de référence n'est pas stable, le texte est repris et testé à nouveau | 0.5.0, puis 0.6.0 | Projet |
| 6. Déclaration | Le comité déclare le texte Candidate | 1.0.0-candidate.1 | Candidate |
| 7. Publication | Le comité recommande la publication ; le directeur général signe l'acte, qui fixe la date d'effet et les vagues | 1.0.0 | Publiée |
| 8. Évolution compatible | La représentation d'une personne par une autre est ajoutée en exigences DEVRAIT ; revues ordinaires | 1.1.0 | 1.1.0 Publiée ; 1.0.0 Dépréciée |
| 9. Évolution cassante | Le contenu du jeton délégué change ; une note de migration est publiée ; la 1.1.0 reste servie au moins douze mois | 2.0.0 | 2.0.0 Publiée ; 1.1.0 Dépréciée, puis Retirée à sa date de fin |

## L'outillage

Le dépôt de référence (G1) porte tout le processus : les textes, les propositions, les commentaires, les versions et leur publication.

| Élément | Règle |
|---|---|
| Textes | En Markdown, une spécification par dossier ; la branche principale contient le dernier état approuvé par le groupe de travail |
| Proposition de spécification | Déposée dans le dépôt, selon le modèle du guide de contribution (A4) |
| Demande de modification | Une demande par changement, qui décrit son motif, les exigences touchées et l'effet attendu sur la version ; elle est relue avant d'être intégrée |
| Commentaires | Déposés dans le dépôt ou adressés au secrétariat ; versés au registre des commentaires de la version |
| Versions | Chaque version, de travail ou publiée, est marquée par une étiquette qui porte l'identifiant et le numéro : `togostack-bb-identite-1`.0.0 |
| Publication | Le portail et les documents sont produits à partir de l'étiquette de la version publiée ; ils ne sont jamais retouchés à la main |
| Archives | Toutes les versions, retirées comprises, restent consultables |
| Droits d'écriture | Tenus par le secrétariat : le rapporteur intègre les demandes de son groupe ; l'étiquette d'une version publiée est posée par le secrétariat après la signature de l'acte |

Tant que le dépôt de référence n'est pas ouvert, les propositions, demandes de modification et commentaires sont adressés à la Gouvernance digitale de l'ATD, qui les enregistre et les y versera.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRO-27 | DOIT | Chaque changement d'un texte DOIT passer par une demande de modification, relue avant son intégration. | Test | Charte |
| PRO-28 | DOIT | Chaque version DOIT être marquée dans le dépôt par une étiquette qui porte son identifiant et son numéro. | Test | Nouveau |
| PRO-29 | DOIT | Le texte publié sur le portail DOIT être produit à partir de l'étiquette de la version publiée. | Test | Nouveau |
| PRO-30 | DOIT | Toute version, même retirée, DOIT rester consultable dans les archives du dépôt. | Revue | Nouveau |
