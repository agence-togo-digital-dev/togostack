# Profils de déploiement et architecture embarquée

`togostack-profils` · Version `1.0.0` · `togostack-embarque` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

Cette page réunit les [Profils de déploiement](#premiere-partie-profils-de-deploiement) (`togostack-profils`) et l'[Architecture embarquée pour les environnements contraints](#seconde-partie-architecture-embarquee-pour-les-environnements-contraints) (`togostack-embarque`).

## Première partie : Profils de déploiement

### En bref

Une brique de la TOGOSTACK offre les mêmes interfaces partout ; ce qui change d'une administration à l'autre, c'est où elle s'exécute et qui l'exploite. Les profils de déploiement fixent ces deux choix, en quatre situations types.

| Profil | Pour qui | Ce que l'administration exploite | Ce qui reste national |
|---|---|---|---|
| Hébergé | Communes, petites administrations, administrations sans équipe informatique | Rien : elle utilise des instances partagées où ses données sont cloisonnées | Tout, y compris l'exploitation |
| Standard | Ministères et établissements dotés d'une équipe informatique | Sa propre pile : applications, point d'échange, bureau, connaissance locale, agents IA | Les briques communes : identité des citoyens, médiateur, passerelle, registres |
| Confidentiel | Systèmes qui traitent des données classifiées | Une pile isolée, y compris sa passerelle de modèles et ses traces | Rien en temps réel ; seules les mises à jour entrent |
| Périphérie | Sites isolés : centres de santé, postes agricoles, mairies rurales | Un sous-ensemble embarqué sur un équipement léger | Tout le reste ; le site se resynchronise au retour de la connexion |

Une administration choisit son profil, et peut en changer sans refaire ses agents IA ni sa base de connaissance. Plusieurs profils peuvent coexister dans une même administration. Par exemple, le ministère de la Santé exploite sa pile en Standard à Lomé, tandis qu'un centre de santé de Dapaong fonctionne en Périphérie, rattaché à cette pile.

### Objet et état

Ce document définit les quatre profils de déploiement, les règles d'affectation d'un système à un profil, les règles de passage d'un profil à l'autre et les repères de dimensionnement.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-profils` |
| Livrable | B7 du catalogue, Profils de déploiement |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | Architecture de référence (B1, `togostack-architecture`) ; exigences transversales (B5, `togostack-cfr`), thème DEP ; architecture embarquée (B12, `togostack-embarque`) ; résilience, exploitation et support (B9, `togostack-resilience`) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Les obligations propres à ce document portent le préfixe PRF ; leur niveau s'écrit en capitales, dans la colonne Niveau et dans l'énoncé. Elles complètent les exigences DEP-01 à DEP-08 des exigences transversales (B5) sans les répéter.

Le profil dit où et par qui une brique est exploitée ; la classe de service (Critique, Importante, Standard) dit le niveau de disponibilité attendu. Les deux sont indépendants : une brique de classe Critique peut être déployée dans tous les profils.

### Les quatre profils

#### Profil Hébergé

Avec le profil Hébergé, une administration utilise la TOGOSTACK sans rien exploiter elle-même.

| Aspect | Ce que prévoit le profil |
|---|---|
| Ce qu'elle reçoit | Un espace dans les instances partagées de chaque brique dont elle a besoin : guichet, bureau et gestion électronique des documents (GED), backend métier, connaissance, agents IA. Ses agents publics ont leur compte dans l'annuaire national hébergé. |
| Ce qui la protège | Ses données sont cloisonnées des autres administrations (DEP-03) : aucun utilisateur ni agent IA d'une autre administration ne les lit, et l'exploitant ne les consulte que pour ses missions, avec trace. |
| Ce qu'elle garde | La propriété de ses données, leur export complet à tout moment (DAT-09), le paramétrage de ses démarches et la validation de sa connaissance. |
| Qui exploite | Un opérateur désigné pour chaque brique commune, sous la régulation de l'Agence Togo Digital (ATD), dans un centre de données situé au Togo. |

#### Profil Standard

Le profil Standard est celui d'une administration qui exploite sa propre pile, raccordée aux briques communes.

| Aspect | Ce que prévoit le profil |
|---|---|
| Ce qu'elle exploite | Ses applications métier, son point d'échange vers le médiateur, son bureau et sa GED, sa base de connaissance locale, ses agents IA métier ; le cas échéant son fournisseur d'identité, fédéré au niveau national. |
| Ce qu'elle utilise au niveau national | L'authentification des citoyens par l'e-ID, le plan de contrôle du médiateur, la passerelle nationale de modèles, le registre des agents IA, les registres de référence, le catalogue national. |
| Ce qu'elle remonte | Les métadonnées et l'index de sa connaissance validée, ses traces au format commun, l'état de santé de ses briques. |
| Ce qui continue en cas de coupure | Ses briques locales continuent de fonctionner ; seuls les échanges avec le niveau national sont suspendus (QUA-05). |

#### Profil Confidentiel

Le profil Confidentiel s'applique aux systèmes qui traitent des données classifiées ; il isole la pile, au prix d'une exploitation plus lourde.

| Aspect | Ce que prévoit le profil |
|---|---|
| Isolement | Aucune donnée classifiée ne sort de l'installation ; les traces restent sur place, au format commun (DEP-06). |
| IA sur place | Les modèles sont servis par une passerelle locale, sur du matériel situé dans l'installation ; c'est la seule dérogation admise à l'appel de la passerelle nationale (AGT-02). |
| Mises à jour | Les versions de la distribution et les correctifs entrent par un circuit contrôlé, vérifiés avant installation. |
| Homologation | Le système est homologué selon la procédure propre au profil, avec l'Agence nationale de la cybersécurité (ANCy) ; cette homologation peut remplacer DEP-06 par des règles plus strictes. |
| Contrôle | Le régulateur et l'ANCy peuvent auditer sur place ; les résultats de ces audits ne sont pas publics. |

#### Profil Périphérie

Le profil Périphérie rend le service sur un site isolé, à connexion ou alimentation instables, et le resynchronise sans perte.

| Aspect | Ce que prévoit le profil |
|---|---|
| Ce qui est sur place | Le sous-ensemble embarqué de la TOGOSTACK, défini dans l'architecture embarquée (B12) : saisie et suivi des démarches, documents, copie datée des données de référence nécessaires, petits modèles locaux le cas échéant. |
| Ce qui ne l'est pas | Les fonctions qui exigent une vérification en ligne, comme une signature qualifiée ou un paiement, sont mises en attente et exécutées au retour de la connexion, sans être présentées comme faites. |
| Synchronisation | Les données saisies hors connexion sont transmises au retour de la connexion, réconciliées et tracées (DEP-08). |
| Rattachement | Chaque site en Périphérie est rattaché à une administration en profil Hébergé ou Standard, qui en assure l'exploitation à distance. |

Il est proposé que l'architecture embarquée précise le profil Périphérie, sans former un cinquième profil ; la décision reste ouverte (DA-32). Une brique déclare sa variante embarquée, ou indique qu'elle n'en a pas (DEP-05).

### Comparaison des profils

#### Ce qui change et ce qui ne change pas

| Aspect | Hébergé | Standard | Confidentiel | Périphérie |
|---|---|---|---|---|
| Interfaces des briques | Identiques | Identiques | Identiques | Identiques, sous-ensemble |
| Lieu d'exécution | Centre de données national | Administration ou centre de données de son choix au Togo | Installation isolée | Site isolé, équipement léger |
| Exploitant | Opérateur national | Administration | Administration, personnel habilité | Administration de rattachement |
| Identité des agents publics | Annuaire national hébergé | Annuaire de l'administration, fédéré | Annuaire local | Cache local, durée bornée |
| Passerelle de modèles | Nationale | Nationale | Locale | Petits modèles locaux, ou nationale en ligne |
| Échanges avec les autres administrations | Point d'échange mutualisé | Point d'échange local ou mutualisé | Point d'échange dédié, restreint | Différés |
| Traces | Cloisonnées, nationales | Locales, remontées | Locales, non remontées | Locales, remontées en différé |
| Fonctionnement sans le niveau national | Non | Oui, briques locales | Oui, entièrement | Oui, sous-ensemble embarqué |

#### Les briques par profil

Chaque spécification de brique décrit son comportement dans chaque profil (DEP-01). Le tableau donne la règle générale.

| Ensemble de briques | Hébergé | Standard | Confidentiel | Périphérie |
|---|---|---|---|---|
| Confiance et identité | National | National, fournisseur d'identité local possible | Local | Cache local |
| Médiateur d'échange | Point d'échange mutualisé | Point d'échange local | Point d'échange dédié | Différé |
| Guichet, paiements, messagerie | National | National | Local si nécessaire | Saisie locale, envoi différé |
| Bureau, GED, backend métier | Instance partagée | Local | Local | Sous-ensemble embarqué |
| Base de connaissance | Espace cloisonné | Local, fédéré | Local, non fédéré | Copie locale datée |
| Briques d'IA | National | National | Local | Petits modèles locaux |

### Affecter un système à un profil

#### Les critères

Le profil d'un système se déduit de quatre critères, examinés dans cet ordre ; le premier qui s'applique l'emporte.

| N° | Critère | Profil |
|---|---|---|
| 1 | Le système traite des données classifiées au sens de la grille nationale de classification | Confidentiel |
| 2 | Le système rend le service sur un site dont la connexion ou l'alimentation sont instables | Périphérie, rattaché à un site en Hébergé ou Standard |
| 3 | L'administration dispose d'une équipe capable d'exploiter une pile dans la classe de service requise, ou d'un prestataire sous contrat qui le fait | Standard |
| 4 | Dans tous les autres cas | Hébergé |

#### La décision

L'administration propose son profil dans le dossier d'architecture de son projet ; la revue d'architecture le confirme. Le choix du profil Confidentiel est validé avec l'ANCy. Le profil retenu est inscrit au registre national des systèmes d'information.

#### Changer de profil

Un changement de profil n'oblige à refaire ni les agents IA ni la base de connaissance (DEP-04). Il suit un plan de bascule écrit (PRF-06).

| Passage | Ce qui se fait |
|---|---|
| De Hébergé à Standard | L'administration reçoit l'export complet de ses données, de ses paramétrages et de sa connaissance, les installe dans sa pile par la distribution automatisée, puis bascule ses utilisateurs ; l'opérateur national efface ensuite ses données des instances partagées et en remet la preuve écrite. |
| De Standard à Hébergé | Le chemin inverse, avec un import contrôlé par l'opérateur. |
| Vers ou depuis Confidentiel | Le changement suppose une nouvelle homologation ; les données classifiées ne transitent jamais par une instance partagée. |

### Dimensionnement

#### Les repères

Le dimensionnement d'une installation dépend du nombre d'utilisateurs, du volume de démarches et de l'usage de l'IA. Les repères ci-dessous servent à préparer un dossier d'architecture ; ils sont recalés sur les mesures des déploiements pilotes.

| Profil | Taille type | Repère de calcul | IA |
|---|---|---|---|
| Hébergé | Une commune : quelques dizaines d'agents publics | Aucune infrastructure propre ; quote-part des instances partagées | Appels à la passerelle nationale, dans le quota de l'administration |
| Standard | Un ministère : quelques centaines à quelques milliers d'agents publics | Serveurs d'application, base de données redondée si classe Critique, stockage de la GED, point d'échange | Appels à la passerelle nationale ; calcul local pour l'indexation de la connaissance |
| Confidentiel | Un service restreint | Comme Standard, en double site isolé si classe Critique | Processeurs graphiques locaux pour servir les modèles retenus |
| Périphérie | Un site : quelques agents publics | Un équipement léger, à faible consommation, avec stockage chiffré et batterie ou panneau solaire | Petits modèles locaux, ou aucun |

#### Les déclarations attendues

Chaque spécification de brique déclare, pour chaque profil, ses besoins minimaux en calcul, mémoire, stockage et réseau, ainsi que ses objectifs de temps de réponse et de charge (QUA-11). La distribution de référence fournit pour chaque profil un dimensionnement par défaut, que l'administration ajuste.

### Règles des profils

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| PRF-01 | DOIT | Le dossier d'architecture d'un système DOIT indiquer son profil, justifié par les critères de la section 3.1. | Revue | Nouveau |
| PRF-02 | DOIT | Un système qui traite des données classifiées DOIT être déployé en profil Confidentiel, après validation de l'ANCy. | Audit | P1 |
| PRF-03 | DOIT | Une instance partagée du profil Hébergé DOIT être exploitée dans un centre de données situé au Togo. | Audit | DAT-12 |
| PRF-04 | NE DOIT PAS | L'exploitant d'une instance partagée NE DOIT PAS consulter les données d'une administration hors de ses missions ; chaque consultation est journalisée (SEC-08). | Audit | Nouveau |
| PRF-05 | DOIT | L'opérateur DOIT fournir à une administration en profil Hébergé, à sa demande et à tout moment, l'export complet de ses données, de ses paramétrages et de sa connaissance. | Test | DAT-09 |
| PRF-06 | DOIT | Un changement de profil DOIT suivre un plan de bascule écrit, qui prévoit la preuve écrite de l'effacement des données dans l'ancien profil. | Revue | Nouveau |
| PRF-07 | DOIT | Un site en profil Périphérie DOIT être rattaché à une administration en profil Hébergé ou Standard, qui l'exploite à distance. | Revue | Nouveau |
| PRF-08 | DOIT | En profil Périphérie, une opération qui exige une vérification en ligne DOIT être mise en attente, sans être présentée à l'usager comme exécutée. | Test | DEP-08 |
| PRF-09 | DOIT | En profil Confidentiel, toute version ou tout correctif DOIT entrer par un circuit contrôlé et être vérifié avant installation. | Audit | Nouveau |
| PRF-10 | DOIT | Chaque spécification de brique DOIT déclarer ses besoins minimaux en ressources pour chaque profil. | Revue | QUA-11 |

---

## Seconde partie : Architecture embarquée pour les environnements contraints

### En bref

Un centre de santé rural de la région des Savanes, un poste agricole ou une mairie éloignée rendent le service même quand la connexion ou le courant manquent. L'architecture embarquée décrit le sous-ensemble de la TOGOSTACK qui tient sur un équipement léger, fonctionne hors connexion et se resynchronise sans perte.

| Contrainte du terrain | Réponse de l'architecture embarquée |
|---|---|
| Connexion absente ou intermittente | Service rendu hors connexion ; échanges mis en file et transmis au retour du réseau |
| Faible débit | Synchronisation différentielle et compressée ; priorité aux données sur les documents lourds |
| Alimentation instable | Équipement à faible consommation, batterie ou panneau solaire ; écritures protégées contre les coupures |
| Peu de compétences sur place | Installation et mises à jour à distance ; aucune compétence informatique requise sur place |
| Risque de vol ou de perte du matériel | Stockage chiffré, effacement à distance, durée de validité bornée des données et des droits |
| Accès limité aux modèles d'IA | Petits modèles locaux pour les tâches simples, ou aucune IA hors connexion |

Il est proposé que l'architecture embarquée précise le profil Périphérie (B7), sans en faire un cinquième profil ; la décision reste ouverte (DA-32). Un site embarqué est toujours rattaché à une administration en profil Hébergé ou Standard, qui l'exploite à distance.

### Objet et état

Ce document définit le sous-ensemble embarqué de la TOGOSTACK, son fonctionnement hors connexion, sa synchronisation, la protection du matériel, et ce que chaque spécification de brique déclare de sa variante embarquée.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-embarque` |
| Livrable | B12 du catalogue, Architecture embarquée pour les environnements contraints |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | Profils de déploiement (B7, `togostack-profils`) ; exigences transversales (B5, `togostack-cfr`), exigences QUA-05, DEP-05 et DEP-08 ; principes directeurs (B2, `togostack-principes`), P7 ; sécurité et sûreté de l'IA (B8, `togostack-surete-ia`) |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Les obligations propres à ce document portent le préfixe EMB ; leur niveau s'écrit en capitales, dans la colonne Niveau et dans l'énoncé.

### Les sites embarqués

#### Les situations types

| Site | Usage | Briques sollicitées |
|---|---|---|
| Centre de santé | Dossier patient de proximité, vaccination, déclaration des naissances, données de santé publique | Identité (cache), connaissance clinique, saisie et suivi, extension santé |
| Poste agricole | Recensement des exploitants, distribution d'intrants, suivi des parcelles, conseil agricole | Identité (cache), saisie et suivi, information géographique, connaissance agricole |
| Mairie rurale | État civil, demandes des usagers, guichet assisté | Identité (cache), guichet en mode déconnecté, gestion électronique des documents (GED) |
| Équipe mobile | Campagne de recensement, de vaccination ou d'enrôlement | Saisie sur tablette, synchronisation par un site relais |

#### L'équipement de référence

Un site embarqué fonctionne sur un équipement unique : un petit serveur ou un ordinateur de terrain renforcé, à faible consommation, avec stockage chiffré, alimentation secourue et, selon le site, une ou plusieurs tablettes. La distribution de référence en fournit une image prête à installer. Les tablettes d'une équipe mobile peuvent se synchroniser sur l'équipement du site, qui se synchronise lui-même avec le niveau national.

### Le sous-ensemble embarqué

#### Ce qui est embarqué et ce qui ne l'est pas

Une brique a une variante embarquée, une variante réduite, ou aucune ; chaque spécification de brique le déclare (DEP-05).

| Brique | Variante embarquée | Ce qu'elle fait sur place |
|---|---|---|
| Identité et délégation | Réduite | Authentifie les agents publics du site par un cache de leurs droits, valable une durée bornée ; aucune nouvelle délégation à un agent IA hors connexion |
| Guichet et workflow | Oui | Saisie des demandes, étapes d'instruction locales, numéro de suivi provisoire |
| Bureau de travail et GED | Réduite | Documents du site ; documents lourds synchronisés en dernier |
| Base de connaissance fédérée | Oui | Copie datée de la connaissance validée utile au site |
| Registres et référentiels | Réduite | Copie datée des données de référence nécessaires, en lecture seule |
| Information géographique | Réduite | Fonds de carte et couches du territoire du site |
| Messagerie et notifications | Réduite | SMS (messages courts) par un modem local quand le réseau mobile existe sans Internet |
| Passerelle de modèles | Réduite | Petits modèles locaux pour la recherche, la transcription ou la traduction, si l'équipement le permet |
| Médiateur d'échange | Non | Échanges mis en file et transmis par le site de rattachement |
| Paiements, signature qualifiée | Non | Opération mise en attente ; jamais présentée comme faite |
| Habilitation des tiers, registre des agents IA, catalogue | Non | Restent au niveau national |

#### Ce qui attend le retour de la connexion

Certaines opérations exigent une vérification que le site ne peut pas faire seul. Hors connexion, elles sont mises en attente, signalées comme telles à l'usager, et exécutées au retour de la connexion : un paiement, une signature qualifiée, une décision qui dépend d'un registre national non copié, l'admission d'un nouvel utilisateur.

### Hors connexion et synchronisation

#### Le fonctionnement hors connexion

| Règle | Ce qu'elle impose |
|---|---|
| Écriture locale d'abord | Toute saisie est écrite sur l'équipement, de façon protégée contre une coupure de courant, avant d'être mise en file d'envoi. |
| Identifiants locaux | Un enregistrement créé hors connexion reçoit un identifiant unique généré localement, qui ne peut entrer en collision avec celui d'un autre site ; l'identifiant national est attribué à la synchronisation et relié au premier. |
| Droits bornés | Les droits des agents publics du site sont mis en cache pour une durée maximale, valeur à fixer par l'acte de publication ; à l'échéance sans resynchronisation, seules la consultation et la saisie restent possibles. |
| Données datées | Chaque copie locale porte sa date ; l'interface l'affiche quand elle est ancienne. |

#### La synchronisation

Au retour de la connexion, le site transmet ses données dans un ordre fixé, puis reçoit les mises à jour.

- D'abord les traces et les journaux, puis les données saisies, puis les documents ; les données urgentes, comme une alerte sanitaire, passent avant tout.

- La transmission est reprise là où elle s'est arrêtée ; une coupure en cours de transfert ne fait rien perdre ni rien dupliquer.

- Les échanges avec les autres administrations passent par le point d'échange du site de rattachement, donc par le médiateur ; le site n'ouvre aucun canal direct.

- La synchronisation peut se faire par un support physique chiffré quand aucun réseau n'est disponible pendant longtemps.

#### Les conflits

Une même donnée peut avoir été modifiée sur le site et au niveau national pendant la coupure. La règle de résolution dépend de la donnée et est déclarée par la brique.

| Cas | Règle |
|---|---|
| Donnée de référence | Le registre de référence l'emporte ; la modification locale est rejetée et signalée |
| Donnée produite par le site | La saisie du site l'emporte si personne d'autre ne l'a modifiée ; sinon, les deux versions sont gardées et un agent public tranche |
| Ajout sans modification | Les deux ajouts sont conservés ; les doublons possibles sont signalés pour fusion |
| Opération mise en attente devenue impossible | L'opération est annulée et l'usager est prévenu, par SMS si possible |

Aucune donnée n'est écrasée sans trace : chaque résolution est journalisée.

### Protection du matériel

Un équipement de terrain peut être volé, perdu ou endommagé ; la sécurité ne peut pas reposer sur sa garde.

| Mesure | Ce qu'elle impose |
|---|---|
| Chiffrement | Le stockage est chiffré ; la clé n'est jamais stockée en clair sur l'équipement. |
| Durée de vie bornée | Les données personnelles copiées sur le site sont limitées à ce dont il a besoin, et purgées après synchronisation selon leur durée de conservation locale. |
| Effacement et révocation à distance | Un équipement déclaré perdu est révoqué : ses certificats et ses droits sont retirés, et ses données effacées à sa prochaine connexion. |
| Démarrage contrôlé | Seule l'image signée de la distribution peut démarrer sur l'équipement. |
| Traces | Les traces locales sont scellées et remontées à la synchronisation. |

### L'IA embarquée

Un petit modèle local peut aider sur place, dans des tâches limitées et à faible risque : rechercher dans la connaissance copiée, transcrire une note vocale, traduire une consigne. Il suit les mêmes règles que tout agent IA.

- Le modèle embarqué est inscrit au registre des agents IA et évalué comme tout modèle, y compris dans les langues du site (sécurité et sûreté de l'IA, B8).

- Il ne s'appuie que sur la connaissance validée copiée sur le site, et en cite la source.

- Aucune action irréversible ni aucune préparation de décision de risque élevé n'est faite hors connexion par un agent IA.

- Ses traces sont remontées à la synchronisation, pour la surveillance nationale.

### Exploitation à distance

| Activité | Comment elle se fait |
|---|---|
| Installation | Le site est installé à partir de l'image de la distribution, puis enrôlé auprès du site de rattachement par une procédure documentée qui ne demande aucune compétence informatique sur place. |
| Mises à jour | Les mises à jour sont transmises en différé, vérifiées par signature, appliquées hors des heures de service, et annulables en cas d'échec. |
| Supervision | L'état de santé, le niveau de batterie, l'espace de stockage et la date de dernière synchronisation sont remontés et suivis par le site de rattachement. |
| Support | Un agent public du site est formé aux gestes de premier niveau ; le reste est traité à distance. |

### Règles de l'embarqué

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| EMB-01 | DOIT | Chaque spécification de brique DOIT déclarer sa variante embarquée, réduite ou absente, et ce qu'elle fait sur place. | Revue | DEP-05 |
| EMB-02 | DOIT | Un site embarqué DOIT être rattaché à une administration en profil Hébergé ou Standard qui l'exploite à distance. | Revue | B7 |
| EMB-03 | DOIT | Toute saisie DOIT être écrite sur l'équipement, de façon protégée contre une coupure de courant, avant d'être mise en file d'envoi. | Test | DEP-08 |
| EMB-04 | DOIT | Un enregistrement créé hors connexion DOIT recevoir un identifiant unique local, relié à l'identifiant national à la synchronisation. | Test | Nouveau |
| EMB-05 | DOIT | Un droit mis en cache sur un site DOIT avoir une durée de validité maximale, au-delà de laquelle seules la consultation et la saisie restent possibles. | Test | P4 |
| EMB-06 | DOIT | Toute opération de paiement, de signature qualifiée ou d'admission d'un utilisateur demandée hors connexion DOIT être mise en attente et signalée comme telle. | Test | PRF-08 |
| EMB-07 | DOIT | La synchronisation DOIT reprendre là où elle s'est arrêtée, sans perte ni doublon. | Test | DEP-08 |
| EMB-08 | DOIT | Un échange d'un site avec une autre administration DOIT passer par le point d'échange de son site de rattachement. | Audit | ARC-03 |
| EMB-09 | DOIT | Chaque brique DOIT déclarer sa règle de résolution des conflits, qui n'écrase aucune donnée sans trace. | Revue | Nouveau |
| EMB-10 | DOIT | Le stockage d'un équipement embarqué DOIT être chiffré, sans que la clé y figure en clair. | Audit | SEC-06 |
| EMB-11 | DOIT | Un équipement déclaré perdu DOIT pouvoir être révoqué et ses données effacées à distance. | Test | Nouveau |
| EMB-12 | NE DOIT PAS | Un équipement embarqué NE DOIT PAS démarrer sur une autre image que l'image signée de la distribution. | Test | Nouveau |
| EMB-13 | DOIT | Un modèle d'IA embarqué DOIT être inscrit au registre des agents IA et évalué dans les langues du site. | Revue | AGT-01 |
| EMB-14 | NE DOIT PAS | Un agent IA NE DOIT PAS faire d'action irréversible hors connexion. | Test | IA-04 |
| EMB-15 | DEVRAIT | Une donnée personnelle copiée sur un site DEVRAIT être limitée au besoin du site et purgée après synchronisation. | Audit | DAT-08 |
