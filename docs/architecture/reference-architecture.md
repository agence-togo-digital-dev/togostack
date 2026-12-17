# Architecture de référence (B1)

> **Livrable :** B1 du catalogue · **Version source :** `v0.1` (`0.1`) · **État A3 :** `Projet` (soumis à la revue d'architecture le 17 décembre 2026 ; non validé) · **Disponibilité :** `Documentée`

## En bref

Une administration garde la maîtrise de ses dossiers et de ses décisions. Elle utilise les services communs pour identifier les personnes, vérifier les droits et échanger avec les autres administrations. Ce document situe les fonctions entre la pile mutualisée, la pile par administration et la couche d'interfaces.

> **Note sur le décompte des briques :** B1 v0.1 reprend le décompte de `DA-19` (**21 briques**, en fusionnant lac de données/décisionnel et en rattachant le logiciel métier au périmètre propre de l'administration). Le catalogue publié en rubrique [Briques](../building-blocks/README.md) conserve les **23 briques** distinctes dans l'attente de l'arbitrage final de `DA-19`.

## 1. Vue d'ensemble et frontières de responsabilité

La **pile mutualisée** fournit les capacités nationales. Chaque administration dispose d'un espace métier (**pile par administration**) qui peut être hébergé pour son compte. La **couche d'interfaces** relie ces ensembles et distingue les voies d'accès selon l'acteur : usager ou agent public, agent IA inscrit, ou organisme tiers.

![Architecture de référence TOGOSTACK B1](assets/b1-reference-architecture.png)

- **Lecture des flux** : le médiateur d'échange relie l'administration A et l'administration B pour le transport des requêtes et réponses ; ses points d'échange peuvent être distribués. Le bandeau des interfaces ne suppose pas un serveur central unique recevant tout le trafic.
- **Responsabilité métier** : A décide sur le dossier ; B garantit la donnée de référence qu'il produit ; l'opérateur du médiateur assure le transport et ses preuves sans trancher le dossier ni devenir propriétaire des pièces.

## 2. Répartition entre capacité mutualisée et responsabilité de l'administration

| Briques du catalogue | Capacité mutualisée proposée | Responsabilité de l'administration |
|---|---|---|
| Identité et délégation · Autorisations fines | Fédérer les identités et porter le mandat de l'utilisateur | Définir les rôles métier et vérifier les droits sur chaque dossier |
| Signature électronique · Portefeuille et attestations vérifiables | Fournir les services de signature et de vérification | Désigner le signataire, émettre l'acte et traiter les rectifications |
| Habilitation des tiers · Consentement | Référencer les tiers admis et fournir les mécanismes de preuve | Contrôler le périmètre, la finalité et l'accord applicable |
| Médiateur d'échange · Guichet et workflow | Relier les membres et proposer un point d'entrée commun | Publier les opérations et paramétrer le circuit d'instruction |
| Paiements · Messagerie et notifications | Fournir les interfaces de paiement et d'envoi | Fixer le tarif, rapprocher le règlement et choisir le destinataire |
| Catalogue et gouvernance des données · Registres et référentiels | Publier les descriptions et permettre la découverte des sources | Tenir le registre maître et corriger les données à la source |
| Lac, produits de données et décisionnel · Information géographique | Partager les outils d'analyse et les référentiels géographiques | Définir les produits autorisés, leur qualité et les usages admis |
| Base de connaissance fédérée · Archivage électronique | Fédérer les index et fournir les fonctions de conservation | Valider les contenus, fixer leur portée et gérer leur cycle de vie |
| Passerelle de modèles et d'outils · Registre des agents | Référencer les agents et contrôler les appels aux modèles | Déclarer chaque agent, son propriétaire et ses outils |
| Concepteur d'agents et de serveurs MCP · Observabilité et sûreté de l'IA | Fournir les outils de conception, de mesure et d'évaluation | Tester les scénarios métier et suspendre un agent défaillant |
| Bureau de travail et GED | Distribuer un environnement commun de travail documentaire | Organiser les espaces, les dossiers et les accès |

## 3. Interfaces et circulation des données

### Choisir la voie d'accès

| Situation | Chemin attendu | Contrôle déterminant |
|---|---|---|
| Deux briques d'une même administration | Appel de l'API documentée (médiateur facultatif) | Aucun accès direct à la base de la brique voisine (`ARC-01` à `ARC-03`) |
| Deux administrations | Point d'échange du consommateur → médiateur → point du fournisseur → API métier | Vérification de l'opération autorisée et des droits effectifs (`ARC-03`, `SEC-03`) |
| Organisation extérieure | Point d'accès des tiers sur VPN ou SD-WAN avec TLS mutuel | Vérification de l'habilitation, du certificat et du périmètre (`DA-02`, `ARC-04`, `ARC-11`) |
| Agent IA | Connecteur MCP de la brique pour les outils ; passerelle nationale pour les modèles (sauf profil Confidentiel) | Limitation au mandat reçu ; trajet interadministrations si applicable (`IA-03`, `AGT-02`) |

### Contrat entre producteur et consommateur

Le fournisseur publie une description OpenAPI versionnée précisant identifiants, données strictement utiles, erreurs et conditions de reprise. L'adaptateur d'un système ancien traduit les formats en dehors du médiateur (précisions attendues dans [B3](interoperability.md)). Pour une opération d'écriture, le consommateur conserve la référence de requête et vérifie l'état avant toute relance.

### Données, index et connaissance

Le registre du producteur fait foi (`DAT-06`, `DAT-07`). Seul un contenu validé et de portée générale remonte au niveau national (`DAT-14`), sous réserve des limites du profil Confidentiel (`DEP-06`). Pour le secteur santé, le format retenu est `FHIR` (`DA-01`, version ouverte en `DA-31`).

## 4. Parcours de référence (GovTech Sandbox)

Scénario proposé sur données fictives (demande d'attestation auprès de A avec vérification d'un attribut auprès du registre B) :

| Étape | Traitement attendu | Preuve à examiner |
|---|---|---|
| 1. Ouvrir | Authentification de la personne (ou compte de l'agent public au guichet assisté) | Référence du dossier, acteur et bénéficiaire distincts |
| 2. Préparer | Saisie autonome ou tâche bornée confiée à un agent IA inscrit | Mandat, échéance, outil demandé et source consultée |
| 3. Vérifier | Appel de A vers B via le médiateur sur le seul attribut requis | Références d'échange corrélées chez A et B sans recopie dans les journaux |
| 4. Instruire | Présentation à l'agent public habilité qui décide et motive | Identité du décideur, motif, état antérieur et nouvel état |
| 5. Délivrer | Émission de l'acte, signature, archivage et notification | Référence unique de l'acte et preuve de notification |
| 6. Réexaminer | Contestation humaine ; correction éventuelle renvoyée au producteur B | Lien entre réexamen, réponse et dossier initial |

Variantes obligatoires à rejouer : **réponse tardive de B** (brouillon conservé, « Vérification en attente », déduplication à la reprise) et **retrait du mandat IA en cours de démarche** (refus de l'appel suivant de l'agent IA, continuité du dossier par le parcours ordinaire).

## 5. Déploiement, reprise et dossier de revue

Les quatre profils de déploiement (`Hébergé`, `Standard`, `Confidentiel`, `Périphérie`) conservent les mêmes contrats d'interface ([Profils de déploiement](deployment-profiles.md)). En cas de coupure, le mode dégradé ne crée aucun droit supplémentaire ; au retour du réseau, les opérations admissibles sont rapprochées et les conflits isolés pour traitement humain.

### Dossier attendu pour un premier raccordement

| Question de revue | Élément attendu | Renvoi |
|---|---|---|
| Que peut-on réutiliser ? | Fiche `A8`, fonction couverte, version et écart démontré (`e-ID`, `RSIA`, `GNDAD`, `GouvCheck`) | `EXI-03` à `EXI-05` |
| Qui fait foi ? | Carte des données : producteur, registre maître, copies et fraîcheur | `DAT-01`, `DAT-06`, `DAT-07` |
| Où passent les appels ? | Schéma des frontières et séquences nominale, refus, délai dépassé et reprise | `ARC-01` à `ARC-04` |
| Que peut faire l'IA ? | Carte d'agent, outils, limites, mandat et validation humaine | `IA-03` à `IA-05`, `AGT-01` à `AGT-05` |
| Comment vérifier ? | Essais sur données fictives et trajectoire des écarts | `B2`, `B7`, `F11` |
