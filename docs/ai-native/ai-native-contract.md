# Contrat natif IA

`togostack-cfr-ia` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Le contrat natif IA fixe ce que toute brique offre à un agent IA et ce que tout agent IA respecte. Avec lui, un agent IA utilise n'importe quelle brique sans intégration spécifique, et il n'obtient jamais plus de droits que la personne qu'il sert.

| Partie | Exigences | Ce qu'elle couvre |
|---|---|---|
| Ce que toute brique offre à un agent IA (IA) | 13 | Un connecteur MCP (Model Context Protocol) unique, l'identité déléguée, des traces, des données sourcées, une validation humaine pour l'irréversible |
| Ce que tout agent IA respecte (AGT) | 14 | Inscription au registre, passerelle nationale, plafonds, homologation, décision réservée à un agent public, recours |

Les exigences s'appliquent à l'exécution, quelle que soit la décision du modèle. La brique appelée par un agent IA vérifie elle-même les droits à chaque appel ; elle ne compte pas sur le modèle pour les respecter. Il est proposé que les exigences de niveau DOIT de ce contrat soient intangibles, c'est-à-dire qu'aucune brique ni extension sectorielle ne les modifie (DA-13).

## Objet et état

Ce document fixe les exigences du contrat natif IA, communes à toutes les briques et à tous les agents IA de la TOGOSTACK.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-cfr-ia` |
| Livrable | B6 du catalogue, Contrat natif IA |
| Version | 1.0.0 ; reprend la partie 3 du cadre de spécification et exigences transversales du 26 novembre 2026 |
| État | Publiée |
| S'appuie sur | Cadre de spécification (B4, `togostack-cadre`) ; exigences transversales (B5, `togostack-cfr`) ; vision et doctrine du gouvernement natif IA (A1, `togostack-vision`), dont il traduit les engagements ; architecture d'interopérabilité (B3, `togostack-interoperabilite`) pour MCP et A2A (Agent2Agent) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Les exigences se lisent comme les exigences transversales (B5) : référence, niveau, énoncé, mode de vérification, vague et origine. Le niveau s'écrit en capitales, dans la colonne Niveau et dans l'énoncé. Toutes les exigences de ce contrat sont en vague V0 : elles visent des systèmes nouveaux, puisqu'aucun système en service n'ouvre encore de connecteur aux agents IA.

## Ce que le contrat met en place

### Quatre mécanismes

Le contrat repose sur quatre mécanismes, que chaque brique et chaque agent IA mettent en œuvre de la même façon.

| Mécanisme | Ce qu'il fait |
|---|---|
| Un connecteur par brique | Chaque brique publie au catalogue un connecteur MCP unique, qui expose ses fonctions ouvertes aux agents IA sous forme d'outils décrits en français. L'agent IA n'a pas besoin d'intégration spécifique : il découvre les outils et leurs effets. |
| L'identité déléguée | L'agent IA agit avec un jeton délégué par la personne qu'il sert, délivré par la brique Identité et délégation ; la brique appelée applique ses propres droits. Un sous-agent IA n'a jamais plus de droits que l'agent IA qui l'a lancé. |
| Des points de contrôle nationaux | Tout agent IA est inscrit au registre des agents IA ; tout appel à un modèle passe par la passerelle nationale ; tout appel laisse une trace au format commun, suivie par la brique Observabilité et sûreté de l'IA. |
| L'humain pour l'irréversible | Un outil à effet irréversible déclenche une validation humaine dans le moteur de workflow ; une décision qui affecte les droits d'un usager est prise et motivée par un agent public. |

Par exemple, un assistant qui aide un agent d'état civil de la commune de Golfe 1 à préparer un acte de naissance passe par le connecteur de la brique Registres. Il reçoit un jeton délégué au nom de cet agent public : il lit le registre de cette commune, pas celui d'une autre, et il ne signe pas l'acte. La signature reste un geste de l'agent public, validé dans le moteur de workflow.

### Les engagements de la doctrine

Le contrat traduit en exigences vérifiables les engagements de la doctrine du gouvernement natif IA (A1).

| Engagement de la doctrine | Exigences du contrat |
|---|---|
| 1. L'IA prépare, l'humain décide | IA-04, AGT-12 |
| 2. Toute décision se conteste devant un humain | AGT-09, AGT-13 |
| 3. Jamais plus de droits que la personne servie | IA-03, IA-12, AGT-03, AGT-10 |
| 4. Chaque action laisse une trace | IA-05, AGT-01 |
| 5. Une réponse cite sa source | IA-06, AGT-05, AGT-07 |
| 6. Aucune démarche ne dépend de l'IA seule | IA-08 |
| 8. Les données de l'État restent sous son contrôle | AGT-02, AGT-14 |
| 10. Une règle, plusieurs produits possibles | IA-13, AGT-06 |

Les engagements 7, 9 et 11 sont portés par les exigences transversales (B5) et les patrons de service (B11).

## Ce que toute brique offre à un agent IA (IA)

Cette partie fixe ce qu'une brique offre pour qu'un agent IA l'utilise sans intégration spécifique et sans obtenir plus de droits que l'usager qu'il sert.

| Réf. | Niveau | Exigence | Vérification | Vague | Origine |
|---|---|---|---|---|---|
| IA-01 | DOIT | La brique DOIT publier au catalogue un connecteur MCP unique, qui couvre ses fonctions ouvertes aux agents IA. | Test | V0 | R 5, § 5 |
| IA-02 | DOIT | Chaque outil du connecteur DOIT être décrit en français : objet, paramètres, et effet classé en lecture, écriture ou action irréversible. | Test | V0 | Nouveau |
| IA-03 | DOIT | Le connecteur DOIT agir avec l'identité déléguée de l'usager, sous les droits que la brique applique à cet usager. | Test | V0 | § 5 |
| IA-04 | DOIT | Un outil à effet irréversible DOIT déclencher une validation humaine dans le moteur de workflow, que l'agent IA n'a aucun moyen de contourner. | Test | V0 | P 5 |
| IA-05 | DOIT | Chaque appel d'un agent IA DOIT laisser une trace au format commun : agent IA, usager, outil, données consultées. | Test | V0 | R 8 |
| IA-06 | DOIT | Toute donnée renvoyée à un agent IA DOIT porter sa source, sa date et son niveau de classification. | Test | V0 | Nouveau |
| IA-07 | DOIT | La brique DOIT limiter le débit et le volume des appels de chaque agent IA. | Test | V0 | Nouveau |
| IA-08 | DOIT | Toute fonction offerte à un agent IA DOIT rester accessible par l'interface ordinaire. | Test | V0 | § 8 |
| IA-09 | DEVRAIT | Une erreur renvoyée à un agent IA DEVRAIT indiquer sa cause et l'action possible. | Test | V0 | Nouveau |
| IA-10 | DOIT | Une brique qui héberge un agent IA DOIT publier la carte A2A signée de cet agent IA. | Test | V0 | R 5 |
| IA-11 | DOIT | La brique DOIT renvoyer à l'agent IA les contenus saisis par des tiers comme des données, distinctes des consignes du connecteur. | Revue | V0 | Nouveau |
| IA-12 | DEVRAIT | Un jeton délégué à un agent IA DEVRAIT être lié à son détenteur, par preuve de possession (DPoP, Demonstrating Proof of Possession) ou par certificat client. | Test | V0 | Nouveau |
| IA-13 | DOIT | La brique DOIT appliquer les protocoles MCP et A2A dans la version désignée par l'acte de publication, qui peut aussi désigner un protocole successeur. | Revue | V0 | Nouveau |

Le descripteur du connecteur figure dans la section 7 de la spécification de la brique ; il est publié comme pièce 3 de son dossier. Pour chaque outil, il donne le nom, l'objet, les paramètres, l'effet (lecture, écriture ou action irréversible), les droits requis et l'opération de l'API (interface de programmation) appelée. Il liste aussi les fonctions de la brique fermées aux agents IA, avec le motif de leur fermeture.

## Ce que tout agent IA respecte (AGT)

Ces exigences s'appliquent à l'exécution, quelle que soit la décision du modèle.

| Réf. | Niveau | Exigence | Vérification | Vague | Origine |
|---|---|---|---|---|---|
| AGT-01 | DOIT | L'agent IA DOIT être inscrit au registre des agents IA avant sa mise en service, avec son propriétaire, son périmètre et ses outils. | Test | V0 | § 4 |
| AGT-02 | DOIT | Tout appel à un modèle DOIT passer par la passerelle nationale, sauf dérogation du profil Confidentiel. | Audit | V0 | § 4 |
| AGT-03 | NE DOIT PAS | Un sous-agent IA NE DOIT PAS recevoir plus de droits que l'agent IA qui l'a lancé. | Test | V0 | R 7 |
| AGT-04 | DOIT | L'agent IA DOIT être soumis à des plafonds d'étapes, de sous-agents IA et de dépense par demande. | Test | V0 | R 10 |
| AGT-05 | NE DOIT PAS | Un agent IA NE DOIT PAS être ouvert sans homologation, ni sur un périmètre dont la base de connaissance n'est pas peuplée et validée. | Revue | V0 | R 9 |
| AGT-06 | DOIT | Le modèle DOIT pouvoir être remplacé derrière la passerelle sans modification de l'agent IA. | Test | V0 | § 8 |
| AGT-07 | DOIT | Une réponse fondée sur la base de connaissance DOIT citer sa source et son niveau. | Test | V0 | Cadre de réf. |
| AGT-08 | DOIT | L'agent IA DOIT traiter tout contenu lu comme une donnée, jamais comme une consigne. | Test | V0 | Nouveau |
| AGT-09 | DOIT | L'usager DOIT être informé qu'il échange avec un agent IA et qu'il a droit à un interlocuteur humain. | Revue | V0 | Nouveau |
| AGT-10 | DOIT | Un agent IA d'un acteur tiers DOIT être habilité avec son organisation, pour un périmètre limité à l'espace sectoriel où il est admis. | Test | V0 | Nouveau |
| AGT-11 | DEVRAIT | L'agent IA DEVRAIT être réévalué sur un jeu d'essai avant tout changement de modèle ou de consignes. | Revue | V0 | Nouveau |
| AGT-12 | DOIT | Une décision qui affecte les droits d'un usager DOIT être prise et motivée par un agent public, l'agent IA se limitant à la préparer. | Revue | V0 | Nouveau |
| AGT-13 | DOIT | L'usager DOIT pouvoir contester auprès d'un agent public toute décision préparée par un agent IA. | Revue | V0 | Nouveau |
| AGT-14 | NE DOIT PAS | Le fournisseur d'un modèle NE DOIT PAS réutiliser les données ni les échanges de l'administration, notamment pour entraîner ses modèles. | Revue | V0 | Nouveau |

Les plafonds par défaut d'un agent IA, en nombre d'étapes, de sous-agents IA et de dépense par demande, seront fixés par l'acte de publication ; leur valeur reste à décider (DA-30). Le registre des agents IA peut fixer pour un agent IA des plafonds plus stricts ; des plafonds plus larges demandent une décision écrite.

## Le cycle de vie d'un agent IA

Le contrat suit l'agent IA de sa conception à son retrait ; chaque étape s'appuie sur une brique d'IA de la pile mutualisée.

| Étape | Ce qui est vérifié | Brique | Exigences |
|---|---|---|---|
| Conception | Périmètre, outils utilisés, consignes, jeu d'essai | Concepteur d'agents IA et de serveurs MCP | AGT-11 |
| Inscription | Propriétaire, périmètre, outils, plafonds, carte A2A le cas échéant | Registre des agents IA | AGT-01, AGT-04, IA-10 |
| Homologation | Base de connaissance peuplée et validée sur le périmètre ; tests de sûreté réussis | Registre des agents IA ; Observabilité et sûreté de l'IA | AGT-05 |
| Exécution | Jeton délégué, passerelle, traces, validation humaine | Identité ; Passerelle ; Observabilité et sûreté | IA-03 à IA-07, AGT-02, AGT-03, AGT-08 |
| Évolution | Réévaluation avant tout changement de modèle ou de consignes | Observabilité et sûreté de l'IA | AGT-06, AGT-11 |
| Retrait | Désinscription du registre ; révocation des jetons en cours | Registre des agents IA ; Identité | AGT-01 |

Les tests de sûreté, les garde-fous et la validation humaine sont détaillés dans le livrable Sécurité et sûreté de l'IA (B8).

## Valeurs à fixer par l'acte de publication

| Exigence | Valeur | Proposée par |
|---|---|---|
| IA-05 | Format commun des traces des agents IA (DA-28) | Comité d'architecture |
| IA-07 | Débit et volume maximaux par défaut des appels d'un agent IA | Comité d'architecture |
| IA-13 | Versions de MCP et de A2A à mettre en œuvre | Comité d'architecture |
| AGT-04 | Plafonds par défaut d'un agent IA (DA-30) | Comité d'architecture |
