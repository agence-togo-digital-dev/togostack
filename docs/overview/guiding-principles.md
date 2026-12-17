# Principes directeurs (B2)

> **Livrable :** B2 du catalogue · **Version source :** `v0.1` · **État A3 :** `Projet` (soumis à la revue d'architecture le 17 décembre 2026 ; non validé) · **Disponibilité :** `Documentée`

## En bref

Les huit principes directeurs guident les choix d'architecture de la TOGOSTACK. Pour chaque principe, la fiche précise le risque à éviter, les attentes en conception et une vérification réalisable avant le pilote. Le document [Architecture de référence (B1)](../architecture/reference-architecture.md) situe ces contrôles dans le système.

> **Statut des huit formulations (source B2 `v0.1`) :** les renvois du cadre de spécification permettent de reconstituer les thèmes de `P1` à `P5`, `P7` et `P8`, dont la rédaction finale reste à confirmer sur le cadre de référence du 20 novembre 2026. Le sujet d'origine de **`P6` est inconnu** ; la fiche `P6` ci-dessous présente une **hypothèse de travail** sur la traçabilité des actions, sans qu'aucun écart de conformité ne puisse être attribué au numéro `P6` sur cette base.

## 1. Profils et responsabilité des données

### P1 · Conserver les mêmes interfaces

Une application utilise le même contrat de service quel que soit le profil de déploiement.

Une commune peut commencer sur une instance hébergée puis exploiter ses propres services. Si le changement impose de réécrire les clients, la mutualisation enferme la commune dans son choix initial.

| Application | Attendu en revue |
|---|---|
| Conception | Conserver opérations, schémas, erreurs et sens métier. Décrire les contraintes locales dans la configuration et documenter les états d'attente hors connexion. |
| Vérification | Rejouer la même demande en profils Hébergé et Standard. Comparer les réponses et vérifier que le client, l'agent IA et la base de connaissance restent utilisables sans réécriture. |
| Références | `DEP-01`, `DEP-02`, `DEP-04` · [B1](../architecture/reference-architecture.md) · B7. |

### P2 · Maintenir la responsabilité du producteur

Pour chaque donnée, désigner le producteur responsable et le système qui fait foi.

Deux copies modifiables d'une même attestation peuvent diverger. L'usager risque alors de devoir faire corriger une erreur dans plusieurs administrations.

| Application | Attendu en revue |
|---|---|
| Conception | Inscrire la source, l'identifiant, la date de lecture et la règle de fraîcheur. Adresser les corrections au producteur. Distinguer une copie de consultation d'une nouvelle donnée métier. |
| Vérification | Corriger une valeur dans le registre source. Vérifier la mise à jour des copies autorisées et la visibilité de leur date. Une copie périmée ne doit pas fonder une décision exigeant une donnée à jour. |
| Références | `DAT-01`, `DAT-06`, `DAT-07`, `DAT-16` · [B1](../architecture/reference-architecture.md). |

**Cas particulier à instruire :** un éventuel dépôt de santé partagé exige de préciser qui produit, conserve, rectifie et diffuse chaque information. Le choix de FHIR (`DA-01`) règle le format d'échange ; il ne suffit pas à attribuer ces responsabilités.

## 2. Identité et autorisations

### P3 · Fédérer les identités par des normes ouvertes

Les services délèguent l'authentification à la brique [Identité et délégation](../building-blocks/identity/README.md) et s'appuient sur des protocoles ouverts.

Un usager qui passe du guichet à un autre service doit pouvoir conserver son identité. Des comptes créés séparément compliquent la révocation des accès et le rapprochement des dossiers.

| Application | Attendu en revue |
|---|---|
| Conception | Appliquer les conventions OAuth 2.0 et OpenID Connect retenues dans le cadre. Distinguer la personne, son organisation et le service appelant. Documenter le raccordement du fournisseur d'identité. |
| Vérification | Faire reconnaître une même personne par deux services de démonstration. Vérifier que le second service refuse un jeton destiné au premier et propose le parcours d'authentification prévu. |
| Références | `SEC-01`, `SEC-02` · `togostack-bb-identite` `v0.1` · `DA-36`. |

### P4 · Vérifier les droits à chaque appel

Le service contrôle l'action demandée sur la ressource visée, pour la personne concernée et dans les limites du mandat.

Une identité valide ne donne pas accès à tous les dossiers. L'habilitation d'une organisation ne donne pas à chacun de ses agents les mêmes prérogatives.

| Application | Attendu en revue |
|---|---|
| Conception | Distinguer l'acteur, le bénéficiaire, l'application et l'agent IA éventuel. Ne pas substituer le compte du service à l'utilisateur. Limiter chaque sous-agent aux droits effectivement délégués. |
| Vérification | Accorder la lecture d'un dossier et tenter sa modification. Retirer ensuite le mandat et répéter la lecture. Contrôler les deux refus et vérifier qu'aucun état métier n'a changé. |
| Références | `SEC-03`, `SEC-04`, `SEC-09` · `IA-03`, `IA-12` · `AGT-03`. |

**Conséquence pour un échange interadministrations :** le médiateur identifie les systèmes qui échangent ; le fournisseur conserve la décision d'autoriser l'opération métier. La preuve de transport et la preuve de l'autorisation répondent à deux questions différentes.

## 3. Décision humaine et traçabilité

### P5 · Réserver la décision à la personne compétente

Une décision qui affecte les droits d'un usager appartient à un agent public qui la motive. Toute action irréversible d'un outil exige une validation humaine.

Une réponse plausible peut s'appuyer sur une règle périmée. Le décideur a besoin des sources, de la faculté de corriger la proposition et de la possibilité de la refuser.

| Application | Attendu en revue |
|---|---|
| Conception | Placer la validation dans le moteur de workflow. Présenter les éléments utiles, le contenu exact à valider et ses conséquences. Prévoir une voie de contestation et un parcours sans IA. |
| Vérification | Tenter une délivrance sans validation. Vérifier le blocage, puis faire modifier la proposition par l'agent habilité. L'acte émis doit reprendre la version validée et son motif. |
| Références | `IA-04`, `IA-08` · `AGT-09`, `AGT-12`, `AGT-13` · `QUA-04`. |

### P6 · Hypothèse à arbitrer — traçabilité des actions

> **Hypothèse à arbitrer :** les renvois disponibles dans les documents sources ne permettent pas d'identifier le `P6` d'origine. La traçabilité est proposée ici à titre d'hypothèse de travail. Aucun écart de conformité ne doit être attribué au numéro `P6` sur cette base ; les exigences de traçabilité doivent être examinées sous leurs propres identifiants (`SEC-08`, `SEC-13`, `SEC-14`, `IA-05`, `IA-06`, `AGT-07`).

Formulation proposée uniquement : une action doit pouvoir être expliquée à partir de sa source, de son auteur, de son mandat et de son résultat.

| Application | Attendu en revue |
|---|---|
| Conception | Relier par une référence commune les appels, les sources et la validation. Limiter les journaux aux éléments utiles. Conserver les traces classifiées dans le périmètre habilité. |
| Vérification | Sur un dossier fictif, faire reconstituer la chaîne de décision par un réviseur habilité. Vérifier qu'il distingue l'auteur de la proposition et le décideur sans consulter de secrets. |
| Références | Fondements thématiques uniquement · `SEC-08`, `SEC-13`, `SEC-14`, `IA-05`, `IA-06`, `AGT-07`. |

## 4. Continuité et réversibilité

### P7 · Préserver le service local en cas de coupure

Les fonctions locales qui disposent des données et des autorisations requises restent utilisables quand le niveau central est indisponible.

Un incident réseau ne devrait pas effacer une saisie ni contraindre un usager à recommencer sa démarche. Inversement, une vérification distante manquante ne peut pas être considérée comme réussie.

| Application | Attendu en revue |
|---|---|
| Conception | Lister les actions locales, celles à différer et celles à suspendre. Afficher l'état réel du dossier, conserver les opérations en attente et prévoir le traitement des conflits. |
| Vérification | Interrompre le réseau après la saisie, puis pendant la reprise. Rapprocher les opérations locales et distantes. Vérifier qu'aucun dossier ne disparaît et qu'aucun acte n'est émis deux fois. |
| Références | `QUA-05`, `DEP-08` · [B1](../architecture/reference-architecture.md) · B9 et B12. |

### P8 · Rendre les composants remplaçables

Une administration doit pouvoir changer de produit, de modèle ou d'opérateur en conservant les contrats, les données et les fonctions voisines.

Le coût de sortie devient difficile à maîtriser si les dossiers, les règles ou les intégrations dépendent d'un outil unique. Une interface ouverte ne suffit pas lorsque les données restent captives.

| Application | Attendu en revue |
|---|---|
| Conception | Séparer les exigences de l'implémentation de référence. Prévoir l'export complet, la reprise des droits et les contrôles après migration. Le cadre recommande le logiciel libre (`ARC-07`) et demande de justifier les écarts. |
| Vérification | Exporter un jeu d'essai et le réimporter dans un environnement distinct. Comparer les pièces, relations et habilitations. Rejouer le parcours avec le client existant et documenter le retour arrière. |
| Références | `ARC-05` à `ARC-07` · `DAT-09` · `AGT-06` · `DA-05`. |

**Maintien des versions :** `DA-05` fixe un minimum de douze mois pour le maintien d'une version majeure dépréciée après publication de sa remplaçante, sauf retrait pour défaut grave.

## 5. Grille de revue d'une démarche

Exemple de travail : une commune utilise un guichet hébergé pour délivrer une attestation, une autre administration tient le registre de référence, et le demandeur choisit librement de recourir à un assistant IA.

| Point examiné | Preuve attendue | Écart à relever |
|---|---|---|
| `P1 · Profil` | Même contrat et même client utilisés sur deux profils | Adresse métier ou format propriétaire codé dans le client |
| `P2 · Source` | Fiche du registre et résultat d'un essai de correction | Le guichet corrige une copie sans en informer le producteur |
| `P3 · Identité` | Schéma de fédération et essais de jetons acceptés et refusés | Le service impose un mot de passe supplémentaire propre à la démarche |
| `P4 · Droits` | Refus d'un accès hors commune et d'un appel après retrait du mandat | Une application agit avec les privilèges d'un compte partagé |
| `P5 · Décision` | Historique du workflow avec acte validé, décideur, motif et voie de recours | Un outil peut émettre l'attestation sans validation |
| `Traces` | Dossier de preuve reliant proposition, consultation et décision (`SEC-08`, `IA-05` ; rattachement à `P6` à arbitrer) | La trace ne distingue pas l'agent IA du signataire |
| `P7 · Reprise` | Comptage des opérations avant et après deux coupures simulées | La reprise crée un deuxième acte |
| `P8 · Sortie` | Export, rapport de réimport et tests du client inchangé | Les pièces sont récupérées sans leurs liens ni leurs droits |

## 6. Origine et validations attendues

| Principe | Renvoi direct du cadre | Sujet de travail |
|---|---|---|
| `P1` | `DEP-01`, `DEP-02` | Profils et invariance des interfaces |
| `P2` | `DAT-01` | Responsabilité du producteur |
| `P3` | `SEC-02` | Protocoles ouverts d'identité |
| `P4` | `SEC-03` | Contrôle des droits à chaque appel |
| `P5` | `IA-04` | Validation humaine des actions irréversibles |
| `P6` | Aucun renvoi identifié | Sujet d'origine à retrouver |
| `P7` | `QUA-05` | Continuité des services locaux |
| `P8` | `ARC-06`, `ARC-07` | Remplacement du produit et logiciel libre |

Validations attendues avant publication : rapprochement avec la section 2 du cadre de référence du 20 novembre 2026, vérification des essais réalisables dans la GovTech Sandbox, application du processus [A3](specification-process.md) et inscription des arbitrages dans [A7](architecture-decisions.md).
