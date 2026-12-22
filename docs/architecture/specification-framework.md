# Cadre de spécification

`togostack-cadre` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Le cadre de spécification fixe la façon d'écrire toute spécification de la TOGOSTACK : comment on la nomme, comment on écrit une exigence, comment on la vérifie, comment on la numérote, et le plan que suit chaque brique.

Avec lui, une exigence se cite sans ambiguïté dans un marché, un avis conforme ou une autre spécification, et deux briques rédigées par deux équipes différentes se lisent de la même façon.

| Question | Réponse du cadre |
|---|---|
| Comment désigner une spécification ? | Par un identifiant unique, jamais réutilisé : `togostack-bb-identite`, `togostack-cfr`, `togostack-ext-sante` |
| Comment citer une exigence ? | Identifiant du document, croisillon, référence : `togostack-cfr#SEC-03` |
| Quelle force a une exigence ? | DOIT, NE DOIT PAS, DEVRAIT, NE DEVRAIT PAS ou PEUT, et SANS OBJET comme mention d'application, repris des niveaux de GovStack |
| Comment la vérifie-t-on ? | Par un test, une revue ou un audit ; une exigence qu'on ne sait pas vérifier n'est pas publiée |
| Quand s'impose-t-elle à un système existant ? | Selon sa vague : V0 dès la publication, V1 douze mois après, V2 vingt-quatre mois après |
| Comment s'écrit une brique ? | Selon un gabarit en treize sections, dont dix reprises de GovStack et trois propres à la TOGOSTACK |

## Objet et état

Ce document fixe les règles d'écriture des spécifications de la TOGOSTACK et le gabarit des spécifications de brique. Le cycle de vie des spécifications, leurs états et leur publication relèvent du processus de spécification (A3).

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-cadre` |
| Livrable | B4 du catalogue, Cadre de spécification |
| Version | 1.0.0 ; reprend la partie 1 du cadre de spécification et exigences transversales du 26 novembre 2026 |
| État | Publiée |
| S'appuie sur | Modèle et gabarit de spécification de GovStack ; processus de spécification (A3, `togostack-processus`) ; glossaire (A5, `togostack-glossaire`) ; registre des décisions d'architecture (A7, `togostack-decisions` : DA-11 à DA-14) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Les exigences transversales forment le livrable B5 (`togostack-cfr`), et le contrat natif IA le livrable B6 (`togostack-cfr-ia`). Les trois documents se lisent ensemble : le cadre dit comment écrire une exigence, B5 et B6 disent ce que toute brique respecte.

Les règles propres au cadre portent le préfixe CAD. Elles s'appliquent aux rédacteurs de spécifications et sont vérifiées lors de la revue de forme prévue par le processus de spécification.

## Types de documents et identifiants

### Les types de spécification

Chaque spécification porte un identifiant unique, jamais réutilisé, qui sert à la citer dans un marché, un avis conforme ou une autre spécification.

| Type | Forme de l'identifiant | Exemple | Rôle |
|---|---|---|---|
| Cadre | `togostack-cadre` | `togostack-cadre` | Les règles d'écriture des spécifications |
| Exigences transversales | `togostack-cfr`, `togostack-cfr`-[thème] | `togostack-cfr-ia` | Ce que toute brique respecte |
| Brique | `togostack-bb-[nom]` | `togostack-bb-identite` | Une fonction réutilisable et ses interfaces |
| Extension sectorielle | `togostack-ext-[secteur]` | `togostack-ext-sante` | Les règles propres à un secteur |
| Cas d'usage | `togostack-uc-[nom]` | `togostack-uc-courrier` | Un parcours qui combine des briques |

Ces formes transposent le modèle de spécification de GovStack, qui nomme ses documents govstack-bb-[nom] et govstack-cfr-[thème]. Les types « extension » et « cas d'usage » sont propres à la TOGOSTACK. Les autres livrables du catalogue portent un identifiant de la forme togostack-[nom], par exemple `togostack-gouvernance`.

### Règles de nommage

- Le nom est en minuscules, sans accent, avec des tirets.

- Un nom désigne une fonction, jamais un produit : `togostack-bb-identite`, et non le nom du logiciel qui la réalise.

- Un chiffre précédé d'un tiret est réservé à la version : `togostack-bb-identite-1`.2.0.

- Une exigence se cite par l'identifiant du document, un croisillon et sa référence : `togostack-cfr#SEC-03`. Avec la version : `togostack-cfr-1`.0.0#SEC-03.

- Un identifiant retiré n'est jamais réattribué, même à une spécification de même objet.

## Les exigences

### Forme d'une exigence

Une exigence énonce une seule obligation, en une phrase, et dit comment on la vérifie ; une exigence qu'on ne sait pas vérifier n'est pas publiée. Une valeur qui n'est pas encore décidée s'écrit « valeur à fixer par » suivi de l'instance compétente, avec la référence de la décision ouverte correspondante quand elle existe.

Elle s'écrit dans un tableau à cinq colonnes : référence, niveau, énoncé, mode de vérification, origine. Une exigence fonctionnelle de brique remplace l'origine par la fonction clé à laquelle elle se rattache.

| Réf. | Niveau | Exigence | Vérification | Origine |
|---|---|---|---|---|
| FR-01 | DOIT | La brique DOIT délivrer à un agent IA un jeton délégué, limité aux droits de l'usager qui l'a lancé. | Test | KF5 |

Cet exemple est illustratif. Appliqué à une démarche, il signifie qu'un assistant qui aide un usager de Sokodé à demander un extrait d'acte de naissance reçoit un jeton limité aux droits de cet usager : il n'obtient pas l'acte d'une autre personne.

### Mots-clés normatifs

Cinq mots-clés disent la force d'une exigence ; une sixième mention, SANS OBJET, dit qu'elle ne s'applique pas. Ils reprennent les niveaux de GovStack et de la RFC (Request for Comments) 2119.

| Mot-clé | Sens | Écart possible | Équivalent GovStack / RFC 2119 |
|---|---|---|---|
| DOIT | Obligation, opposable une fois la spécification publiée | Seulement par dérogation écrite du régulateur | REQUIRED / MUST |
| NE DOIT PAS | Interdiction, opposable une fois la spécification publiée | Seulement par dérogation écrite du régulateur | MUST NOT |
| DEVRAIT | Recommandation | Autorisé si justifié dans le rapport de conformité | RECOMMENDED / SHOULD |
| NE DEVRAIT PAS | Pratique déconseillée | Autorisée si justifiée dans le rapport de conformité | SHOULD NOT |
| PEUT | Option | Aucune justification demandée | OPTIONAL / MAY |
| SANS OBJET | Ne s'applique pas dans un profil ou une extension, par décision écrite | SANS OBJET | INAPPLICABLE |

Ces mots-clés n'ont ce sens qu'écrits en capitales ; en minuscules, ils n'ont aucune valeur normative. Le mot-clé s'écrit en capitales dans la colonne Niveau et dans l'énoncé, pour que la phrase reste juste quand elle est citée hors du tableau : « La brique DOIT vérifier les droits à chaque appel, sur l'identité de l'usager final. » Une exigence ne contient qu'un mot-clé ; une interdiction s'écrit avec NE DOIT PAS, et non avec une négation ajoutée à DOIT. SANS OBJET ne s'emploie pas dans une phrase : il figure dans la colonne Niveau ou dans une déclaration d'applicabilité, avec la référence de la décision écrite. Les capitales ne se cumulent ni avec le gras ni avec la police de code.

Les capitales sont réservées aux textes normatifs : le cadre, les exigences transversales, le contrat natif IA, les spécifications de brique, les extensions sectorielles et les règles des livrables (GOV, PRO, CTB, GLO, REG, EXI et les préfixes de la famille B). Un guide de mise en œuvre, une page de présentation ou un exemple ne crée aucune obligation et n'en contient pas (CAD-13). Dans le texte courant, on évite les verbes « doit », « devrait » et « peut » quand ils pourraient être pris pour une obligation : on écrit « est tenu de » pour décrire une obligation existante, ou l'on reformule.

### Portée

Une brique ou une extension sectorielle hérite de toutes les exigences transversales. Elle peut les modifier selon leur portée, reprise de GovStack.

| Portée | Ce qu'une brique ou une extension peut faire |
|---|---|
| Intangible | Rien : l'exigence s'applique telle quelle |
| Extensible | La durcir, par exemple passer de DEVRAIT à DOIT, ou fixer une valeur plus stricte |
| Remplaçable | La remplacer ou la déclarer sans objet, en citant l'exigence d'origine |

Il est proposé que, par défaut, les exigences de niveau DOIT et NE DOIT PAS des thèmes Sécurité et IA soient intangibles, et les autres extensibles (DA-13). Une exigence n'est remplaçable que si elle le dit.

### Numérotation

La référence associe un préfixe de deux ou trois lettres et un numéro à deux chiffres : SEC-03. Un numéro retiré n'est jamais réattribué.

| Préfixe | Ce qu'il numérote | Où |
|---|---|---|
| ARC, SEC, DAT, QUA, DEP | Exigences transversales, par thème | `togostack-cfr` (B5) |
| IA, AGT | Exigences du contrat natif IA | `togostack-cfr-ia` (B6) |
| KF | Fonctions clés d'une brique | Chaque spécification de brique |
| FR | Exigences fonctionnelles d'une brique | Chaque spécification de brique |
| CFR | Exigences transversales propres d'une brique, qui étendent ou remplacent une exigence de B5 ou B6 | Chaque spécification de brique |
| T | Tests d'une brique | Chaque spécification de brique |
| Trois lettres propres | Règles d'un livrable : GOV, PRO, CTB, GLO, REG, EXI, CAD, REF, PRI, INT, PRF, SUR, RES, MOD, PAT, EMB, ESP | Le livrable concerné |

### Mode de vérification

Chaque exigence indique l'un de ces trois modes.

| Mode | Preuve attendue |
|---|---|
| Test | Un test automatisé de la suite de conformité réussit |
| Revue | Un document fourni est examiné par le régulateur |
| Audit | Un contrôle sur l'installation est mené, avec l'Agence nationale de la cybersécurité (ANCy) pour la sécurité, et avec l'Instance de protection des données à caractère personnel (IPDCP) pour les données personnelles |

Toute exigence de niveau DOIT ou NE DOIT PAS d'une brique a au moins un test ou une preuve associée, comme le demande le gabarit de GovStack.

### Origine

La colonne « Origine » dit d'où vient l'exigence, pour qu'on puisse remonter à sa justification.

| Mention | Sens |
|---|---|
| P1 à P8 | Un principe directeur (B2) |
| R1 à R10 | Une règle commune du cadre de référence des spécifications du 20 novembre 2026 |
| § n | Une section de ce cadre de référence |
| DA-nn | Une décision du registre des décisions d'architecture (A7) |
| G § n | Une section de la spécification GovStack correspondante |
| Nouveau | Une exigence propre à la TOGOSTACK, sans autre source |

### Vagues d'application

Un nouveau système respecte toutes les exigences de niveau DOIT et NE DOIT PAS dès sa mise en service. Pour les systèmes déjà en production, chacune de ces exigences devient opposable selon une vague, comptée à partir de la date d'effet de la version qui l'introduit.

| Vague | Date à laquelle l'exigence s'impose à un système existant |
|---|---|
| V0 | Dès la date d'effet de la publication |
| V1 | Douze mois après la date d'effet |
| V2 | Vingt-quatre mois après la date d'effet |

La vague de chaque exigence transversale figure dans sa ligne, dans B5 et B6. La trajectoire de chaque système existant est fixée par la politique de mise en conformité de l'existant (F11).

## Les versions

### Numérotation

Une spécification porte un numéro à trois chiffres ; la règle est celle de GovStack.

| Chiffre | Quand il change | Exemple |
|---|---|---|
| Majeur | Le changement peut casser une intégration existante : exigence de niveau DOIT retirée ou réécrite, interface modifiée, modèle de données à migrer. Une note de migration est fournie | 1.4.2 vers 2.0.0 |
| Mineur | Ajout compatible : nouvelle exigence de niveau DEVRAIT ou PEUT, valeurs supplémentaires, précision. Une installation conforme le reste | 1.4.2 vers 1.5.0 |
| Correctif | Correction sans effet visible : coquille, référence mise à jour, exemple aligné | 1.4.2 vers 1.4.3 |

Une exigence n'a pas de version propre : si elle change, c'est le document entier qui change de version. Une nouvelle exigence de niveau DOIT est un changement majeur, sauf si elle ne s'applique qu'aux systèmes nouveaux.

### États

Une version passe par six états : Proposition, Projet, Candidate, Publiée, Dépréciée, Retirée. Seul l'état Publiée peut être rendu opposable, par l'acte de publication. Les états, les passages de l'un à l'autre et l'instance qui en décide sont fixés par le processus de spécification (A3) ; les versions de travail portent les numéros 0.x.y, puis les suffixes -projet.n et -candidate.n.

## Le gabarit d'une spécification de brique

### Les treize sections

Toute brique suit le même plan en treize sections, avec les mêmes titres ; dix viennent du gabarit de GovStack, trois sont ajoutées pour l'IA, les profils et le produit de référence. Toute spécification commence par une ligne d'en-tête : identifiant · Version x.y.z · État · Mise à jour JJ/MM/AAAA.

| N° | Section | Contenu attendu | Origine |
|---|---|---|---|
| 1 | Description | Ligne d'en-tête, auteurs ; résumé ; ce que la brique fait, son contexte, ce qu'elle ne fait pas ; dépendances vers les autres briques | GovStack |
| 2 | Historique des versions | Version, contributeurs, commentaire ; chaque changement marqué « cassant » ou « non cassant » | GovStack |
| 3 | Terminologie | Les seuls termes propres à la brique ; les autres renvoient au glossaire commun | GovStack |
| 4 | Fonctions clés | Les capacités offertes, indépendantes de tout produit : valeur, acteurs, limites. Ce ne sont pas des exigences | GovStack |
| 5 | Exigences fonctionnelles | Comportements attendus, numérotés FR, chacun relié à une fonction clé, avec niveau et mode de vérification | GovStack |
| 6 | Interfaces de service | Points d'accès minimaux, décrits en OpenAPI : méthodes, paramètres, codes de réponse, exigences liées | GovStack |
| 7 | Interfaces pour les agents IA | Connecteur MCP (Model Context Protocol) : liste des outils, effet de chacun, droits requis ; carte A2A (protocole Agent2Agent) si la brique héberge un agent IA ; liste des fonctions fermées aux agents IA | TOGOSTACK |
| 8 | Exigences transversales propres | Seulement ce qui étend ou remplace `togostack-cfr` ou `togostack-cfr-ia`, en citant l'exigence d'origine. Aucun doublon | GovStack |
| 9 | Structures de données | Modèle d'information minimal : ressources, champs obligatoires, règles de validation, lien avec le modèle commun (B10) | GovStack |
| 10 | Enchaînements | Parcours de bout en bout : acteurs, étapes, décisions, traces, erreurs ; au moins un cas d'échec et de reprise | GovStack |
| 11 | Variantes par profil de déploiement | Comportement en Hébergé, Standard, Confidentiel, Périphérie ; variante embarquée ou mention de son absence | TOGOSTACK |
| 12 | Implémentation de référence | Produit, version, configuration, script d'installation. Section informative : elle ne crée aucune exigence ; tableau de maturité du produit, exigence par exigence | TOGOSTACK |
| 13 | Tests et ressources | Définition de la conformité : chaque exigence de niveau DOIT reliée à un test ; guides, cas d'usage, décisions | GovStack |

### Trois règles de rédaction

| Règle | Ce qu'elle impose |
|---|---|
| Le produit en section 12 seulement | Les sections 1 à 11 ne nomment aucun produit (DA-14). |
| Aucun doublon | Une exigence déjà présente dans `togostack-cfr` ou `togostack-cfr-ia` n'est pas répétée dans une brique ; la section 8 ne contient que ce qui l'étend ou la remplace. |
| Chaque exigence reliée | Chaque exigence fonctionnelle se rattache à une fonction clé, et chaque exigence de niveau DOIT à au moins un test de la section 13. |

### Le dossier de brique

La spécification est la première des sept pièces du dossier de brique ; les six autres en dérivent et portent le même numéro de version.

| N° | Pièce | Contenu |
|---|---|---|
| 1 | Spécification | Le document au gabarit ci-dessus |
| 2 | Contrat d'interface | Les fichiers OpenAPI des interfaces de la section 6 |
| 3 | Descripteur pour les agents IA | Le descripteur du connecteur MCP et, le cas échéant, la carte A2A de la section 7 |
| 4 | Schémas de données | Les schémas JSON (JavaScript Object Notation) des structures de la section 9 |
| 5 | Tests | La suite de tests automatisés de la section 13, rejouable sans outil propriétaire |
| 6 | Implémentation de référence | La configuration et le script d'installation du produit de la section 12 |
| 7 | Guide d'intégration | Le guide destiné aux équipes qui raccordent un système à la brique |

### Les extensions sectorielles et les cas d'usage

Une extension sectorielle suit le gabarit d'extension sectorielle (J1) : elle cite les briques qu'elle mobilise, durcit ou remplace les exigences selon leur portée, et ajoute les exigences propres au secteur avec le préfixe de son choix, déclaré en tête du document. Un cas d'usage suit le gabarit de cas d'usage (famille D) et ne crée aucune exigence : il montre des briques à l'œuvre et renvoie à leurs exigences.

## Règles du cadre

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| CAD-01 | DOIT | Toute spécification DOIT porter un identifiant de la forme fixée à la section 1, unique et jamais réattribué. | Revue | DA-12 |
| CAD-02 | DOIT | Le nom d'une spécification DOIT désigner une fonction, jamais un produit. | Revue | DA-14 |
| CAD-03 | DOIT | Une exigence DOIT énoncer une seule obligation, en une phrase, avec un niveau, un mode de vérification et une origine ou une fonction clé. | Revue | GovStack |
| CAD-04 | NE DOIT PAS | Une exigence dont on ne sait pas dire comment la vérifier NE DOIT PAS être publiée. | Revue | GovStack |
| CAD-05 | DOIT | Une brique ou une extension qui modifie une exigence transversale DOIT rester dans les limites de sa portée, en citant l'exigence d'origine. | Revue | GovStack |
| CAD-06 | DOIT | Toute spécification de brique DOIT suivre le gabarit en treize sections, dans l'ordre et avec leurs titres. | Revue | GovStack |
| CAD-07 | NE DOIT PAS | Une spécification de brique NE DOIT PAS nommer de produit dans ses sections 1 à 11. | Revue | DA-14 |
| CAD-08 | DOIT | Toute obligation ou interdiction d'une brique DOIT être reliée à au moins un test ou une preuve. | Test | GovStack |
| CAD-09 | DOIT | Toute exigence transversale DOIT indiquer sa vague d'application. | Revue | Nouveau |
| CAD-10 | DOIT | Chaque pièce du dossier de brique DOIT porter le même numéro de version que la spécification. | Revue | Nouveau |
| CAD-11 | DOIT | Un changement qui peut casser une intégration existante DOIT donner lieu à une nouvelle version majeure, accompagnée d'une note de migration. | Revue | GovStack |
| CAD-12 | DOIT | Le niveau d'une exigence DOIT être écrit en capitales, dans la colonne Niveau et dans l'énoncé. | Revue | Nouveau |
| CAD-13 | NE DOIT PAS | Un guide de mise en œuvre, une page de présentation ou un exemple NE DOIT PAS contenir de mot-clé normatif en capitales. | Revue | Nouveau |
| CAD-14 | DOIT | Une valeur non encore décidée DOIT être écrite « valeur à fixer par » suivi de l'instance compétente. | Revue | Nouveau |
