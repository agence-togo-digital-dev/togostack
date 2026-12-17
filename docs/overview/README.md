# Vue d'ensemble — Présentation, objet et périmètre

> **Identifiants :** `togostack-vision` (A1 `v0.3` / `0.3.0`) · `togostack-presentation` (A10 `v0.1` / `0.1.0`) · **État A3 :** `Projet` (non validé) · **Disponibilité :** `Documentée`

## En bref

La **TOGOSTACK** est le référentiel national d'architecture numérique de l'État togolais : des règles publiques, des briques réutilisables et des tests qui encadrent la construction et l'acquisition des services numériques publics. Elle met en œuvre la doctrine du **gouvernement natif IA** : l'IA prépare, l'humain décide, et chaque action laisse une trace.

> **Note de provenance (DA-07) :** la présentation de l'outil (`togostack-presentation`, livrable A10) et la doctrine du gouvernement natif IA (`togostack-vision`, livrable A1 `v0.3`) ont été séparées par décision `DA-07` le 14 décembre 2026. Cette page synthétise les deux documents sans en modifier le statut `Projet`.

## Pourquoi la TOGOSTACK

La TOGOSTACK répond à quatre difficultés récurrentes et à l'arrivée des agents IA dans les systèmes publics :

| Difficulté constatée | Coût actuel | Réponse de la TOGOSTACK |
|---|---|---|
| Chaque projet reconstruit l'identification, les échanges, le paiement, la signature | Délais et budgets répétés ; multiplication des comptes usagers | Briques communes, spécifiées une fois et réutilisées par tous |
| Les systèmes ne communiquent pas entre eux | L'usager transporte lui-même ses pièces d'une administration à l'autre | Médiateur d'échange obligatoire entre administrations et registres de référence |
| Les choix techniques dépendent de chaque prestataire | Systèmes captifs difficiles à faire évoluer ou remplacer | Spécifications décrivant des fonctions (jamais des produits) et tests publics |
| Les recommandations manquent de force contraignante | Écarts non corrigés entre projets | Décret visé, avis conforme de l'ATD et clauses types de marché |
| Arrivée d'agents IA sans cadre commun | Droits, traces et risques hétérogènes par administration | Contrat natif IA (`togostack-cfr-ia`) et briques IA communes |

## Les six volets de la TOGOSTACK

| Volet | Contenu | Livrables du catalogue |
|---|---|---|
| Architecture de référence et spécifications | Architecture, profils de déploiement, spécifications des briques et exigences | Familles A à D |
| Portail TogoStack | Catalogue des briques, spécifications, documentation, guides développeurs | Familles A à F et J ; catalogue F9 |
| Distribution TogoStack | Dépôt de référence versionné, composants et connecteurs, installation automatisée et tests | G1, G2, F2 à F4 |
| GovTech Sandbox | Environnements isolés d'expérimentation simulant un petit État | G3 à G6 |
| Formation et certification | Formation et certification des professionnels ; qualification des intégrateurs et solutions | I1 ; F9, F10 |
| Ouverture à l'écosystème | Accompagnement des startups, ESN, développeurs ; communauté de pratique | I3, I4 |

S'y ajoutent les textes de la famille H (cadre juridique et commande publique), publiés par leur voie officielle.

## Doctrine du gouvernement natif IA (A1 `v0.3`)

Un gouvernement natif IA conçoit ses services pour que des agents IA puissent y agir au nom des usagers et des agents publics, avec des droits délégués, des traces et une validation humaine. Trois éléments sont indissociables :

1. **Des services ouverts aux agents IA** par une interface décrite et publiée, sans développement spécifique.
2. **Une action toujours rattachée à une personne** : un agent IA agit avec au plus les droits qui lui sont délégués pour une tâche et une durée bornées.
3. **Un humain qui décide** : ce qui touche aux droits d'une personne est décidé et motivé par un agent public ; l'agent IA prépare.

### Les onze engagements de la doctrine

| N° | Engagement | Traduction opérationnelle | Exigences associées |
|---|---|---|---|
| 1 | L'IA prépare, l'humain décide | Toute décision touchant aux droits est prise et motivée par un agent public ; validation humaine non contournable | `AGT-12`, `IA-04` |
| 2 | Toute décision se conteste devant un humain | Information sur l'échange avec un agent IA, accès à un interlocuteur humain et contestation possible | `AGT-09`, `AGT-13` |
| 3 | Jamais plus de droits que la personne servie | Identité déléguée de l'usager ; aucun sous-agent ne reçoit plus de droits que son parent | `IA-03`, `AGT-03`, `SEC-03` |
| 4 | Chaque action laisse une trace | Traçabilité immuable : quel agent IA a fait quoi, pour qui, avec quelles données | `IA-05`, `SEC-08`, `SEC-13` |
| 5 | Une réponse cite sa source | Appui exclusif sur une connaissance validée par son producteur, avec citation de la source | `AGT-07`, `IA-06`, `DAT-03` |
| 6 | Aucune démarche ne dépend de l'IA seule | Toute fonction offerte à un agent IA reste accessible par l'interface ordinaire | `QUA-04`, `IA-08` |
| 7 | Personne n'est laissé de côté | Guichet assisté, SMS, USSD, langues nationales, fonctionnement hors connexion | `QUA-13`, `QUA-14`, `ARC-09`, `DEP-08` |
| 8 | Les données de l'État restent sous son contrôle | Hébergement au Togo des données personnelles et sensibles ; pas de réutilisation par les fournisseurs de modèles ; passerelle nationale | `DAT-12`, `AGT-14`, `AGT-02` |
| 9 | Mutualiser n'est pas centraliser | Propriété de chaque producteur maintenue ; un appel technique ne vaut ni base légale ni consentement | `DAT-01`, `DAT-08` ; Médiateur § 2.2 |
| 10 | Une règle, plusieurs produits possibles | Spécification fonctionnelle sans verrou éditeur ; export des données et substitution des composants et modèles | `ARC-06`, `AGT-06`, `DAT-09` |
| 11 | On part de l'existant, sans le dispenser de la règle | Rattachement des systèmes en service et trajectoire de mise en conformité par vagues | Vagues V0–V2 ; politique F11 |

## Ce que la TOGOSTACK reprend à GovStack et ses apports propres

| Volet GovStack | Reprise TOGOSTACK |
|---|---|
| **GovSpecs** | Structure modulaire, gabarit à 13 sections (dont 10 GovStack + 3 nationales) et niveaux gradués |
| **GovTest** | Bac à sable et implémentation de référence via la GovTech Sandbox et les pilotes |
| **GovLearn** | Guides de mise en œuvre adaptés aux quatre profils de déploiement |
| **GovMarket** | Contrôle de conformité et catalogue des logiciels, étendus aux connecteurs MCP et agents IA et adossés à l'avis conforme |

Apports propres : briques et contrat natif IA, caractère opposable par décret (famille H), ancrage dans les plateformes togolaises ([État des lieux A8](existing-landscape.md)), profil Périphérie / architecture embarquée, langues nationales et extensions sectorielles.

## Navigation dans la rubrique Vue d'ensemble

- [Principes directeurs (B2)](guiding-principles.md)
- [Organisation et mode de lecture du référentiel](reading-guide.md)
- [État des lieux de l'existant (A8)](existing-landscape.md)
- [Charte de gouvernance (A2)](governance.md)
- [Terminologie, conventions, glossaire et acronymes (A5)](terminology-glossary.md)
- [Processus de spécification (A3)](specification-process.md)
- [Guide de contribution (A4)](contributing.md)
- [Registre des décisions d'architecture (A7)](architecture-decisions.md)
- [Historique des versions nationales](version-history.md)
