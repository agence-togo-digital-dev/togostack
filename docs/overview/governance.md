# Charte de gouvernance (A2)

> **Identifiant :** `togostack-gouvernance` · **Livrable :** A2 du catalogue · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` (rédigé le 14 décembre 2026 ; non validé) · **Disponibilité :** `Documentée`

## En bref

La charte de gouvernance fixe qui propose, rédige, valide, publie et contrôle chaque élément de la TOGOSTACK. Elle repose sur une séparation stricte : ceux qui rédigent une règle ne sont pas ceux qui l'appliquent à un projet, et aucun porteur de projet — ATD comprise — ne juge sa propre conformité.

## Principes de gouvernance

1. **Une décision, une autorité** : chaque décision a une seule instance responsable.
2. **La règle, la réalisation et le contrôle séparés** : rédaction, implémentation de référence et conformité relèvent d'équipes distinctes.
3. **Une revue indépendante du porteur** : aucun porteur ne juge sa propre conformité.
4. **Des décisions écrites et motivées** : inscription au [Registre des décisions (A7)](architecture-decisions.md).
5. **Une participation ouverte, des intérêts déclarés** : déclaration d'intérêts et déport obligatoires.
6. **Décider au plus près** : résolution en groupe de travail avant remontée au comité d'architecture ou au régulateur.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `GOV-01` | Doit | Chaque décision prévue par la charte a une seule instance qui en répond | Revue | Nouveau |
| `GOV-02` | Doit | Toute décision d'une instance est inscrite au registre des décisions (A7), avec sa date, ses motifs et les options écartées | Revue | Catalogue |

## Acteurs et instances

### Institutions

| Institution | Rôle dans la TOGOSTACK | Ce qu'elle décide |
|---|---|---|
| **ATD, régulateur** | Publie le référentiel, rend les avis conformes, accorde les dérogations, certifie, tient les registres, pilote l'architecture de référence et gouverne la distribution | Publication, dépréciation, retrait d'une version ; avis conformes ; dérogations ; certifications |
| **Togo AI Lab** | Opérateur : construit et exploite des briques et implémentations de référence (notamment IA) ; contribue à la distribution et à la GovTech Sandbox (convention `H5` à signer) | Organisation technique de ce qu'il opère, dans le respect des spécifications |
| **SIN** | Opérateur d'infrastructures : hébergement et réseau des instances partagées (`H5`) | Organisation technique de ce qu'elle opère |
| **ANCy** | Fixe les règles de sécurité ; homologue les systèmes exposés ou sensibles ; conduit les audits de sécurité | Paramètres de sécurité et homologations de sécurité |
| **ANID** | Opère l'identité fondamentale (`e-ID`) ; consultée sur toute spécification liée | Conditions d'accès à l'`e-ID` |
| **IPDCP** | Contrôle la protection des données personnelles (consultée ; ne vote dans aucune instance pour préserver son indépendance) | Avis et décisions au titre de la loi n° 2019-014 |
| **Ministères et administrations** | Appliquent le référentiel ; contribuent aux groupes ; le ministère chef de file rédige son extension sectorielle | Choix de projet et demandes de dérogation |
| **Éditeurs, intégrateurs, startups** | Contribuent aux groupes de travail ; soumettent leurs logiciels et professionnels aux tests et certifications | Aucune décision au nom de l'État |
| **Ministre chargé du numérique** | Porte le projet de décret ; dernier niveau d'arbitrage et de recours | Recours portant sur un projet de l'ATD |

### Séparation des trois fonctions au sein de l'ATD

| Fonction | Mission | Équipe |
|---|---|---|
| **Conformité** | Instruit avis conformes, dérogations et certifications ; tient les registres ; conduit ou commande les audits | Cellule de conformité de la Gouvernance digitale (ne conduit aucun projet) |
| **Architecture** | Pilote l'architecture de référence ; assure le secrétariat ; fournit des rapporteurs | Gouvernance digitale, hors cellule de conformité |
| **Produit** | Conduit des projets, produits numériques et plateformes | Équipes de projet et de produit de l'ATD |

### Comité d'architecture, groupes de travail et secrétariat

- **Comité d'architecture** : présidé par le responsable de la Gouvernance digitale (`DA-04`). Membres délibératifs : président + 1 représentant Gouvernance digitale, 1 Togo AI Lab, 1 SIN, 1 ANCy, 1 ANID, 3 DSI de ministères par rotation annuelle (membres extérieurs majoritaires). Voix consultative : IPDCP, rapporteurs, invités. Éditeurs/prestataires exclus du comité. Séance mensuelle ; quorum de la moitié dont au moins 2 membres extérieurs. Sur un projet ATD, les membres de l'ATD ne votent pas et le doyen des membres extérieurs préside.
- **Groupes de travail** : créés par le comité, animés par un rapporteur désigné, ouverts sur déclaration d'intérêts.
- **Secrétariat de la TOGOSTACK** : tenu par la Gouvernance digitale ; tient le dépôt de référence `G1`, les ordres du jour, le registre des décisions `A7`, les déclarations d'intérêts et les notes de version `A6`.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `GOV-03` | Doit | La cellule de conformité de l'ATD ne conduit ni ne réalise aucun projet | Audit | Nouveau |
| `GOV-04` | Doit | Les membres extérieurs à l'ATD et aux opérateurs sont majoritaires parmi les membres délibératifs du comité d'architecture | Revue | Nouveau |
| `GOV-05` | Doit | Un éditeur, un intégrateur ou un prestataire ne siège pas au comité d'architecture | Revue | Nouveau |
| `GOV-06` | Doit | Tout membre d'un groupe de travail ou du comité déclare ses intérêts avant de siéger et met sa déclaration à jour chaque année | Audit | Nouveau |
| `GOV-07` | Doit | Un membre se retire de toute délibération qui porte sur un produit, un projet ou un marché dans lequel il a un intérêt | Audit | Nouveau |
| `GOV-08` | Doit | Chaque groupe de travail a un rapporteur désigné par le comité d'architecture | Revue | GovStack |

## Matrice de décision et porteurs des familles

| Famille | Rédige | Valide |
|---|---|---|
| A. Fondations et gouvernance | Gouvernance digitale de l'ATD | Comité d'architecture (charte adoptée par le DG ATD) |
| B. Architecture et exigences transversales | Gouvernance digitale, groupes thématiques, ANCy, IPDCP | Comité d'architecture |
| C. Spécifications de briques | Groupe de travail de chaque brique | Comité d'architecture |
| D. Cas d'usage de référence | Administrations pilotes et Gouvernance digitale | Comité d'architecture |
| E. Guide de mise en œuvre | Opérateurs | Gouvernance digitale |
| F. Conformité, tests et catalogue | Cellule de conformité ; groupes pour les suites de tests ; ANCy | Régulateur |
| G. Distribution et GovTech Sandbox | Togo AI Lab, SIN et équipes de réalisation | Comité d'architecture |
| H. Cadre juridique et commande publique | Juristes de l'ATD et Gouvernance digitale | DG ATD puis procédure gouvernementale |
| I. Communauté, formation et conduite du changement | Gouvernance digitale et opérateurs | DG ATD |
| J. Extensions sectorielles | Ministère chef de file et groupe sectoriel | Comité d'architecture puis avis conforme du régulateur |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `GOV-09` | Doit | Une version ne devient opposable que par l'acte de publication signé par le régulateur | Revue | Cadre de spécification |
| `GOV-10` | Doit | Le comité ne déclare une spécification « Candidate » qu'après un test sur la GovTech Sandbox ou sur un pilote | Revue | Cadre de spécification |
| `GOV-11` | Doit | Une spécification qui touche à la sécurité, à l'identité fondamentale ou aux données personnelles est soumise pour avis à l'ANCy, à l'ANID ou à l'IPDCP avant sa publication | Revue | Nouveau |
| `GOV-12` | Doit | L'implémentation de référence d'une brique est désignée sur la base de mesures publiées, issues des bancs d'essai (G7) | Revue | Catalogue |
| `GOV-13` | Doit | Un correctif de sécurité publié en urgence est confirmé par le comité à sa séance suivante | Revue | Nouveau |

## Indépendance de la revue, arbitrage et révision (`GOV-14` à `GOV-24`)

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `GOV-14` | Doit | Un agent qui a contribué à un projet ne participe pas à l'instruction de son avis conforme, de sa dérogation ou de sa certification | Audit | Nouveau |
| `GOV-15` | Doit | Un projet de l'ATD suit la même procédure, avec les mêmes pièces, la même grille et les mêmes tests, que celui de toute autre administration | Audit | Nouveau |
| `GOV-16` | Doit | L'avis conforme ou la dérogation sur un projet de l'ATD est arrêté par le comité d'architecture, sans vote des membres de l'ATD | Revue | Nouveau |
| `GOV-17` | Doit | Les avis et dérogations rendus sur des projets de l'ATD sont publiés avec leurs motifs | Revue | Nouveau |
| `GOV-18` | Doit | Le régulateur publie chaque année un rapport de la régulation qui distingue les projets de l'ATD des autres projets | Revue | Nouveau |
| `GOV-19` | Devrait | L'application de la charte est revue tous les deux ans par une entité extérieure à l'ATD | Audit | Nouveau |
| `GOV-20` | Doit | Chaque commentaire reçu en consultation sur une spécification reçoit une réponse écrite et publique | Revue | GovStack |
| `GOV-21` | Doit | Un désaccord n'est porté au niveau supérieur qu'avec les positions écrites des parties | Revue | Nouveau |
| `GOV-22` | Doit | Un recours contre une décision qui porte sur un projet ou un logiciel de l'ATD ou d'un opérateur est porté devant le ministre chargé du numérique | Revue | Nouveau |
| `GOV-23` | Doit | Toute modification de la charte est soumise à consultation avant son adoption | Revue | Nouveau |
| `GOV-24` | Doit | Une modification qui touche à l'indépendance de la revue est soumise à l'avis du ministre chargé du numérique | Revue | Nouveau |

## Liens associés

- [Processus de spécification (A3)](specification-process.md)
- [Guide de contribution (A4)](contributing.md)
- [Registre des décisions d'architecture (A7)](architecture-decisions.md)
