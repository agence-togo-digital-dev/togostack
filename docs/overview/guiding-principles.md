# Principes directeurs

`togostack-principes` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Huit principes directeurs disent comment se construit tout système de la TOGOSTACK. Ils précèdent les exigences : chaque exigence du cadre de spécification découle d'au moins un principe, et un cas que les exigences n'ont pas prévu se tranche par les principes.

| N° | Principe | En une phrase |
|---|---|---|
| P1 | Mêmes interfaces partout | Une brique offre les mêmes interfaces quel que soit son profil de déploiement ; seuls changent le lieu d'exécution et l'exploitant |
| P2 | Le producteur reste responsable de ses données | Chaque donnée a un propriétaire, l'administration qui la produit, et un seul lieu de référence |
| P3 | Normes ouvertes | Les interfaces, les formats et les protocoles sont des normes publiques, ouvertes et largement mises en œuvre |
| P4 | Des droits vérifiés à chaque appel, sur la personne servie | Chaque brique vérifie elle-même les droits à chaque appel, sur l'identité de l'usager final et non sur un compte partagé |
| P5 | L'humain décide de ce qui ne se défait pas | Une action irréversible ou une décision qui touche aux droits d'une personne passe par un agent public |
| P6 | Une connaissance validée et sourcée | Un agent IA ne s'appuie que sur une connaissance validée par son producteur, et dit d'où elle vient |
| P7 | Le local continue quand le central s'arrête | Une panne du niveau national ralentit une administration sans l'arrêter |
| P8 | Une règle, plusieurs produits possibles | Une spécification décrit une fonction, jamais un produit ; le produit, le modèle et l'hébergeur restent remplaçables |

Les principes ne remplacent pas les onze engagements de la doctrine du gouvernement natif IA (A1) : les engagements disent ce que l'État promet aux usagers et aux agents publics, les principes disent comment les systèmes sont construits pour tenir ces promesses.

## Objet et état

Ce document énonce les huit principes directeurs de la TOGOSTACK, leur justification et leurs conséquences, et les relie aux exigences qui les appliquent.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-principes` |
| Livrable | B2 du catalogue, Principes directeurs |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | Cadre de référence des spécifications du 20 novembre 2026 ; exigences transversales (B5, `togostack-cfr`) et contrat natif IA (B6, `togostack-cfr-ia`), dont la colonne « Origine » renvoie aux principes sous la forme P1 à P8 ; vision et doctrine du gouvernement natif IA (A1, `togostack-vision`) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Un principe oriente l'écriture des exigences, l'interprétation d'un texte ambigu et l'examen d'une demande de dérogation. Il ne se vérifie pas directement et ne fonde pas à lui seul un refus d'avis conforme : seules les exigences ont cet effet.

Les règles propres à ce document portent le préfixe PRI. Elles disent comment les principes s'utilisent dans la rédaction des spécifications et dans les décisions du comité d'architecture. Leur niveau s'écrit en capitales, dans la colonne Niveau et dans l'énoncé.

## Les huit principes

Chaque principe est présenté de la même façon : son énoncé, la raison qui le fonde, ce qu'il implique, ce qu'il interdit et les exigences qui l'appliquent.

### P1. Mêmes interfaces partout

Une brique offre les mêmes interfaces dans les quatre profils de déploiement, Hébergé, Standard, Confidentiel et Périphérie ; seuls changent le lieu d'exécution et l'exploitant.

Les administrations togolaises n'ont pas les mêmes moyens : une commune n'a pas d'équipe informatique, un ministère en a une, un service de défense traite des données classifiées, un centre de santé rural a une connexion intermittente. Si chaque situation avait ses propres interfaces, chaque application et chaque agent IA devraient être réécrits pour chacune.

En pratique, une application ou un agent IA conçu pour un profil fonctionne dans les autres sans modification. Une administration peut changer de profil, par exemple quitter l'Hébergé pour le Standard quand elle se dote d'une équipe, sans refaire ses agents IA ni sa base de connaissance.

Le principe exclut une fonction propre à un profil, exposée par une interface que les autres profils n'ont pas ; une version « allégée » d'une interface pour le profil Hébergé.

Exigences qui l'appliquent : DEP-01, DEP-02, DEP-04 ; règles des profils de déploiement (B7).

### P2. Le producteur reste responsable de ses données

Toute donnée et tout document ont un propriétaire, l'administration qui les produit, et un seul système maître ; les autres systèmes y renvoient ou en tiennent une copie datée.

Une donnée copiée sans règle diverge : deux administrations finissent par tenir deux versions de la même adresse, de la même situation familiale ou du même diplôme, et personne ne sait laquelle est juste. Mutualiser les outils ne retire pas à l'administration la responsabilité de ce qu'elle produit.

En pratique, une donnée de référence se lit dans son registre de référence, par le médiateur d'échange. Une brique commune n'acquiert aucun droit sur les données qu'elle transporte ou qu'elle héberge. Pouvoir appeler un service ne vaut ni base légale, ni convention de partage, ni consentement.

Le principe exclut une base nationale qui absorberait les données des administrations sans leur accord ; une copie locale non datée et jamais rafraîchie ; un accès direct à la base de données d'une autre brique.

Exigences qui l'appliquent : DAT-01, DAT-06, DAT-07, ARC-02 ; règles du modèle commun de données et de connaissance (B10).

Un écart est assumé dans l'extension santé : la formation sanitaire reste l'auteur de ce qu'elle verse, mais le dépôt central du dossier en tient la copie de référence partagée. L'écart est limité à ce dépôt ; il reste à inscrire au registre des décisions (PRI-05).

### P3. Normes ouvertes

Les interfaces, les formats et les protocoles de la TOGOSTACK sont des normes publiques, ouvertes et largement mises en œuvre : OpenAPI pour les interfaces, OAuth 2.0 et OpenID Connect pour l'identité, MCP (Model Context Protocol) et A2A (Agent2Agent) pour les agents IA, FHIR (Fast Healthcare Interoperability Resources) pour la santé.

Une norme propriétaire lie l'État à son éditeur. Une norme maison isole le Togo du marché : aucun logiciel ne la parle, aucune compétence ne s'y forme ailleurs.

En pratique, la TOGOSTACK n'invente pas de protocole quand une norme existe ; elle en fixe un profil, c'est-à-dire les options retenues et les valeurs imposées. Une norme est citée avec sa version, désignée par l'acte de publication.

Le principe exclut un format d'échange propre à un projet quand une norme couvre le besoin ; une extension non documentée d'une norme.

Exigences qui l'appliquent : ARC-01, ARC-08, SEC-02, IA-13 ; architecture d'interopérabilité (B3).

### P4. Des droits vérifiés à chaque appel, sur la personne servie

Aucune brique ne gère sa propre identité, et chacune vérifie elle-même les droits à chaque appel, sur l'identité de l'usager final et non sur un compte technique partagé.

Un compte technique partagé efface la personne : on ne sait plus qui a consulté quoi, et un agent IA branché sur ce compte hérite de droits que l'usager n'a pas. Faire confiance au réseau ou à l'appelant ne protège pas contre un intermédiaire compromis.

En pratique, l'identité de l'usager, ou sa délégation à un agent IA, voyage avec chaque appel, y compris à travers le médiateur d'échange. La brique appelée décide, même si l'appelant a déjà vérifié.

Le principe exclut un accès accordé parce que l'appel vient du réseau de l'administration ; un compte de service qui agit pour tous les usagers ; un en-tête d'identité non vérifié.

Exigences qui l'appliquent : SEC-01, SEC-03, SEC-09, IA-03, AGT-03 ; architecture d'interopérabilité (B3), section sur le passage du jeton.

### P5. L'humain décide de ce qui ne se défait pas

Une action irréversible, ou une décision qui affecte les droits d'une personne, est validée par un agent public ; l'agent IA la prépare, il ne la prend pas.

Un modèle peut se tromper avec assurance, et une décision administrative engage l'État. La responsabilité d'un acte public reste celle d'une personne identifiée, qui peut le motiver et en répondre.

En pratique, les outils d'un connecteur sont classés en lecture, écriture ou action irréversible ; une action irréversible déclenche une validation humaine dans le moteur de workflow, que l'agent IA ne peut pas contourner. L'usager peut contester devant un agent public toute décision préparée par un agent IA.

Le principe exclut une décision individuelle prise par un agent IA seul ; une validation humaine qui ne serait qu'un clic sans accès au dossier.

Exigences qui l'appliquent : IA-02, IA-04, AGT-12, AGT-13 ; sécurité et sûreté de l'IA (B8).

### P6. Une connaissance validée et sourcée

Un agent IA ne s'appuie que sur une connaissance publiée par son producteur, validée par son responsable données, décrite par la fiche de métadonnées commune ; toute réponse en cite la source et le niveau.

Un agent IA qui répond à partir de documents non validés diffuse des erreurs avec l'autorité de l'État. Citer la source permet à l'usager et à l'agent public de vérifier, et au producteur de corriger.

En pratique, la base de connaissance est fédérée : chaque administration publie et valide sa propre connaissance ; seule la connaissance validée et de portée générale remonte au niveau national. Aucun agent IA n'est ouvert sur un périmètre dont la base n'est pas peuplée et validée.

Le principe exclut un agent IA qui répond sans source ; un corpus chargé en masse sans validation ni propriétaire.

Exigences qui l'appliquent : DAT-02, DAT-03, DAT-11, DAT-14, IA-06, AGT-05, AGT-07 ; modèle commun de données et de connaissance (B10).

### P7. Le local continue quand le central s'arrête

Les briques locales d'une administration continuent de fonctionner quand le niveau national est injoignable ; seuls les échanges avec ce niveau sont suspendus, puis repris sans perte.

Les coupures de réseau et d'électricité sont une réalité dans une partie du territoire. Une architecture qui suppose une connexion permanente laisserait sans service les usagers qui en ont le plus besoin.

En pratique, les droits, les jetons et les données de référence nécessaires au service local sont disponibles sur place, pour une durée bornée. Le profil Périphérie et l'architecture embarquée rendent le service hors connexion et le resynchronisent ensuite. Par exemple, un centre de santé de la préfecture de la Kéran continue d'enregistrer les consultations pendant une coupure, puis les transmet au retour de la connexion.

Le principe exclut une démarche locale bloquée par l'indisponibilité d'un service national qu'elle n'utilise pas ; une resynchronisation qui écrase des données sans les réconcilier.

Exigences qui l'appliquent : QUA-05, DEP-08 ; résilience, exploitation et support (B9) et architecture embarquée (B12).

### P8. Une règle, plusieurs produits possibles

Une spécification décrit une fonction et ses interfaces, jamais un produit ; le produit retenu n'en est que l'implémentation de référence, et l'État peut le remplacer, de même que le modèle d'IA ou l'hébergeur, sans perdre ses données ni refaire les briques voisines.

Les éditeurs, les modèles et les prix changent plus vite que les besoins de l'État. Un système captif d'un produit coûte de plus en plus cher à faire évoluer et ne peut plus être remis en concurrence.

En pratique, le logiciel libre est recommandé ; un autre choix se justifie dans le rapport de conformité (ARC-07). Les données et les documents sont exportables en entier dans des formats ouverts. Le modèle d'IA est appelé par la passerelle, derrière laquelle il peut changer sans que l'agent IA change. Les contenus du référentiel sont tenus dans le dépôt de référence, indépendamment de l'outil qui les publie.

Le principe exclut un nom de produit dans une exigence ; une fonction accessible seulement par l'interface propriétaire d'un éditeur ; un contrat qui empêche l'export des données.

Exigences qui l'appliquent : ARC-06, ARC-07, DAT-09, AGT-06, AGT-14 ; décision proposée DA-14.

## Les principes et la doctrine

### Correspondance avec les engagements de l'État

Les onze engagements de la doctrine du gouvernement natif IA s'appuient chacun sur un ou plusieurs principes.

| Engagement de la doctrine (A1) | Principes | Comment le principe le tient |
|---|---|---|
| 1. L'IA prépare, l'humain décide | P5 | Validation humaine des actions irréversibles et des décisions |
| 2. Toute décision se conteste devant un humain | P5 | Recours auprès d'un agent public |
| 3. Jamais plus de droits que la personne servie | P4 | Identité déléguée, droits vérifiés par la brique appelée |
| 4. Chaque action laisse une trace | P4 | L'identité de la personne et de l'agent IA accompagne chaque appel et chaque trace |
| 5. Une réponse cite sa source | P6 | Connaissance validée, fiche de métadonnées, citation de la source |
| 6. Aucune démarche ne dépend de l'IA seule | P1, P5 | Mêmes fonctions par l'interface ordinaire ; un agent public peut toujours traiter |
| 7. Personne n'est laissé de côté | P1, P7 | Mêmes services dans tous les profils, y compris hors connexion |
| 8. Les données de l'État restent sous son contrôle | P2, P8 | Propriété du producteur ; passerelle nationale ; aucune réutilisation par le fournisseur du modèle |
| 9. Mutualiser sans centraliser | P2 | Le producteur reste responsable ; une brique commune ne crée aucun droit d'accès |
| 10. Une règle, plusieurs produits possibles | P8 | Fonction et produit séparés ; export et remplacement possibles |
| 11. On part de l'existant, sans le dispenser de la règle | P8 | Une plateforme en service devient implémentation de référence si elle respecte la règle |

### Ce que les principes ne couvrent pas

Les principes disent comment construire un système, une fois décidé ce qu'il faut dématérialiser et dans quel ordre. Ces choix relèvent de la stratégie numérique ; le choix des technologies et la politique de sécurité relèvent d'autres livrables.

## Appliquer les principes

### Dans la rédaction des spécifications

Chaque exigence transversale indique dans sa colonne « Origine » le principe dont elle découle, sous la forme P1 à P8. Une exigence fonctionnelle d'une brique n'a pas à citer de principe, mais elle ne peut en contredire aucun.

### Dans l'examen d'une dérogation

Une dérogation porte sur une exigence. Quand une administration demande à s'écarter d'une exigence, le comité d'architecture vérifie que la solution proposée respecte par un autre moyen le principe dont l'exigence découle. Une dérogation qui violerait le principe lui-même est refusée.

### Dans les cas non prévus

Quand un projet présente un cas qu'aucune exigence ne couvre, la revue d'architecture le tranche par les principes. La décision est inscrite au registre des décisions d'architecture, et le comité examine s'il faut en tirer une nouvelle exigence.

### Les tensions entre principes

Deux principes peuvent tirer en sens contraire ; le tableau donne la règle d'arbitrage retenue.

| Tension | Exemple | Arbitrage |
|---|---|---|
| P2 et P7 | Un site isolé garde une copie locale d'un registre de référence | La copie est permise si elle est datée, bornée dans le temps et resynchronisée ; le registre reste le système maître |
| P3 et P8 | Une norme ouverte n'est mise en œuvre que par un seul produit | La norme est retenue ; le comité suit l'apparition d'autres produits avant de rendre l'exigence opposable |
| P4 et P7 | Les droits ne peuvent pas être vérifiés auprès du niveau national pendant une coupure | Les droits mis en cache restent valables pour une durée bornée, puis l'accès est refusé ; aucune action irréversible n'est permise hors connexion sans validation locale |
| P5 et l'efficacité | Un grand volume de décisions simples | L'agent IA prépare et regroupe ; un agent public valide ; aucune décision n'est déléguée à l'IA seule |

## Règles d'application

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRI-01 | DOIT | Chaque exigence transversale DOIT citer dans sa colonne « Origine » le principe dont elle découle, quand elle en découle. | Revue | Cadre |
| PRI-02 | NE DOIT PAS | Une exigence d'une spécification NE DOIT PAS contredire un principe directeur. | Revue | Nouveau |
| PRI-03 | DOIT | Une demande de dérogation à une exigence DOIT montrer que le principe dont l'exigence découle reste respecté par un autre moyen. | Revue | Nouveau |
| PRI-04 | DOIT | Un cas non prévu, tranché par les principes en revue d'architecture, DOIT être inscrit au registre des décisions. | Revue | A7 |
| PRI-05 | DOIT | Un écart assumé à un principe, comme le dépôt central de l'extension santé, DOIT être limité à un périmètre nommé, inscrit au registre des décisions. | Revue | Catalogue |
| PRI-06 | DOIT | La modification d'un principe DOIT suivre le processus de spécification d'une version majeure. | Revue | A3 |
