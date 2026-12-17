# État des lieux de l'existant (A8)

> **Identifiant :** `togostack-existant` · **Livrable :** A8 du catalogue · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` (non validé) · **Disponibilité :** `Documentée`

## En bref

Le Togo dispose déjà de plateformes publiques en production (`e-ID`, `RSIA`, `GNDAD`, `service-public.gouv.tg`, `GouvCheck`, `Keycloak`, `Active Directory`, `E-SUP SIGN`, `GouvPay`, `Géoportail`, `DHIS2`, etc.). Cet état des lieux (photographie datée du **14 décembre 2026**) les recense, rattache chacun à une brique TOGOSTACK et relève ses écarts préliminaires avec les exigences transversales (`togostack-cfr`) et le contrat natif IA (`togostack-cfr-ia`).

> **Ce que ce document n'est pas :** il ne constitue ni un audit, ni un constat formel de non-conformité, ni un avis conforme, et ne fixe pas les délais de mise en conformité (qui relèvent de la politique `F11`). Les rubriques marquées « À relever » attendent des vérifications auprès des détenteurs des systèmes.

Trois constats principaux ressortent :

1. **Le socle d'échange et d'identité existe** : l'`e-ID` couvre plus de 6 millions de personnes (septembre 2026) et le `RSIA` relie les premières administrations selon un modèle fédéré.
2. **Le guichet est en place, les briques d'appui moins** : le `GNDAD` porte 101 démarches en ligne (décembre 2025), mais la signature, le paiement, la messagerie et les registres ne sont pas encore décrits comme des briques communes.
3. **Aucun système n'est encore natif IA** : aucune plateforme recensée ne publie encore de connecteur MCP pour les agents IA, ni de traces au format commun ni d'installation automatisée par la distribution.

## Périmètre et rôles des systèmes

Sont inclus les systèmes publics en production ou en pilote qui remplissent une fonction de brique ou détiennent des données de référence pour plusieurs administrations. Les applications purement consommatrices (telles que `Voyage` ou `Destination Togo`) sont citées sans fiche propre.

| Rôle | Sens | Conséquence |
|---|---|---|
| **Implémentation de référence** | Réalise la fonction de la brique pour tout l'État | Couverture mesurée exigence par exigence en section 12 du dossier de brique ; écarts traités selon `F11` |
| **Implémentation candidate** | Réalise la fonction, mais d'autres options restent ouvertes | Comparaison aux autres candidats avant désignation |
| **Source de référence** | Détient une donnée faisant autorité | Exposé par `togostack-bb-referentiels` et lu via le médiateur (`DAT-07`) |
| **Composant à raccorder** | Remplit une fonction propre et s'appuie sur les briques communes | Délègue l'identité, passe par le médiateur, publie un connecteur MCP |
| **Consommateur** | Utilise des briques sans en fournir | Respecte les exigences d'usage des briques |

## Vue d'ensemble des 17 systèmes recensés

| Système | Fonction actuelle | Brique de rattachement | Rôle |
|---|---|---|---|
| `e-ID` | Enregistrement biométrique et numéro d'identification unique | Identité et délégation ; Registres et référentiels | Source de référence de l'identité des citoyens |
| `RSIA` | Échanges sécurisés entre administrations (modèle fédéré X-Road / PKI) | Médiateur d'échange | Implémentation de référence |
| `GNDAD` | Conception, publication et instruction des démarches en ligne | Guichet et workflow | Implémentation candidate |
| `service-public.gouv.tg` | Point d'entrée usager (web, mobile, WhatsApp) | Guichet et workflow ; Patrons de service (`B11`) | Composant du guichet |
| `GouvCheck` | Vérification de l'authenticité des documents officiels (`CREDEBL`) | Portefeuille et attestations vérifiables | Implémentation de référence proposée |
| `Keycloak`, `Active Directory` | Authentification des agents publics | Identité et délégation | Implémentation de référence |
| `GED` | Gestion électronique des documents | Bureau de travail et GED ; Archivage électronique | Composant à raccorder |
| `Odoo Administration`, `Odoo PMO` | Gestion administrative et pilotage de projets | Backend métier ; Plateforme applicative (`G9`) | Implémentation candidate |
| `E-SUP SIGN`, `PKI gouv` | Signature électronique et certificats | Signature électronique | Implémentation de référence |
| `GouvPay`, paiement mobile | Encaissement des frais de démarche | Paiements | Implémentation candidate |
| Passerelles SMS et e-mail | Notifications aux usagers | Messagerie et notifications | À identifier |
| `Géoportail` | Publication des données géographiques | Information géographique | Implémentation candidate |
| `Journal officiel` | Publication des textes officiels | Base de connaissance fédérée | Source de référence des textes |
| `Langues du Togo` | Ressources pour les langues nationales | Passerelle de modèles ; Banc d'évaluation (`G8`) | Composant à raccorder |
| Registres de l'État | État civil, registre social, RCCM, OTR, CNSS, INAM, agents, foncier | Registres et référentiels | Sources de référence (principal manque du cadre `v0.1`) |
| `DHIS2` | Système national d'information sanitaire | Extension santé ; Lac et produits de données | Composant à raccorder |
| Dossier patient électronique, SIH | Dossier du patient dans les formations sanitaires | Extension santé | Composants à raccorder |

## Couverture des briques par l'existant

| Brique | Existant identifié | Couverture estimée |
|---|---|---|
| Identité et délégation | `e-ID`, `Keycloak`, `Active Directory` | Réalisée ; délégation à un agent IA absente |
| Médiateur d'échange | `RSIA` | Réalisée (couverture détaillée à vérifier) |
| Guichet et workflow | `GNDAD`, `service-public.gouv.tg` | Réalisée |
| Portefeuille et attestations vérifiables | `GouvCheck` | Réalisée pour la vérification |
| Signature électronique | `E-SUP SIGN`, `PKI gouv` | Réalisée |
| Bureau de travail et GED | `GED` | En partie |
| Backend métier | `Odoo Administration`, `Odoo PMO` | Réalisée |
| Information géographique | `Géoportail` | Réalisée |
| Paiements | `GouvPay`, paiement mobile (`T-Money`, `Flooz`) | En partie |
| Messagerie et notifications | Passerelles SMS et e-mail | En partie |
| Registres et référentiels | Registres de l'État dispersés (OTR, CNSS, INAM sur RSIA) | En partie |
| Base de connaissance fédérée | `Journal officiel`, base de support du GNDAD en constitution | En partie |
| Lac, produits de données et décisionnel | `DHIS2` (secteur santé uniquement) | En partie, pour un secteur |
| Autorisations fines ; Catalogue des données ; Archivage ; 4 briques IA | Aucun système recensé | Absente |
| Habilitation des tiers ; Consentement | Ouverture RSIA aux tiers et outils de consentement annoncés | Absentes ; en préparation |

## Registres de l'État et systèmes de santé

- **Registres recensés :** `e-ID` (ANID), État civil (communes ; pilote dans 5 communes via RSIA/Justice depuis décembre 2025), Registre social des personnes et des ménages (clé `e-ID`), Entreprises RCCM (CFE), Contribuables (OTR, raccordé RSIA), Sécurité sociale (CNSS, raccordé RSIA), Assurance maladie (INAM, raccordé RSIA), Agents de l'État (à relever), Foncier et cadastre (à relever).
- **Systèmes de santé :** `DHIS2` (analyse), Dossier patient électronique (pilote), Système d'information hospitalier de 5 hôpitaux (retenu en décembre 2024 avec le Fonds mondial), `INAM`, autres logiciels médicaux à relever. Aucun échange au format `FHIR` (`DA-01`) n'est encore attesté.

## Matrice des écarts sur les plateformes du socle

Grille : `Conforme`, `Partiel`, `Écart`, `À vérifier`, `Sans objet`.

| Exigence | `e-ID` | `RSIA` | `GNDAD` | `GouvCheck` | `Keycloak` | `GED` |
|---|---|---|---|---|---|---|
| `ARC-01` API OpenAPI | À vérifier | À vérifier | À vérifier | À vérifier | Conforme (OIDC) | À vérifier |
| `ARC-03` Échanges interadmin. par médiateur | À vérifier | Sans objet | À vérifier | À vérifier | Sans objet | À vérifier |
| `SEC-01`, `SEC-02` Auth. déléguée, OIDC | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier |
| `SEC-03`, `IA-03` Droits usager, jeton délégué | Sans objet | À vérifier | À vérifier | À vérifier | Partiel | À vérifier |
| `SEC-08`, `SEC-13` Journal commun, scellé | À vérifier | Partiel | À vérifier | À vérifier | À vérifier | À vérifier |
| `DAT-06`, `DAT-07` Système maître, registre | Conforme | Sans objet | À vérifier | À vérifier | Sans objet | À vérifier |
| `DAT-12` Hébergement au Togo | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier |
| `DAT-16` Identifiants nationaux | Conforme | Sans objet | À vérifier | À vérifier | À vérifier | Sans objet |
| `QUA-01`, `QUA-02` Classe, redondance testée | Écart | Écart | Écart | Écart | Écart | Écart |
| `IA-01`, `IA-05` Connecteur MCP, traces IA | Écart | Écart | Écart | Écart | Écart | Écart |
| `DEP-07` Installation par distribution | Écart | Écart | Écart | Écart | Écart | Écart |

Cinq écarts structurants conditionnent la suite : authentification en ligne des citoyens par l'`e-ID` (`DA-36`), échanges hors `RSIA`, registres non encore exposés sur le `RSIA`, maturité de la délégation IA (`Keycloak` 26.8.0 en préversion + traversée du jeton dans le `RSIA`), et absence de classes de service et plans de reprise testés (`QUA-01`, `QUA-02`).

## Règles de tenue à jour (EXI)

| Réf. | Niveau | Règle | Vérification |
|---|---|---|---|
| `EXI-01` | Doit | Tout système public en production qui remplit une fonction d'une brique est inscrit à l'état des lieux, avec sa fiche et son rôle | Audit |
| `EXI-02` | Doit | La fiche d'un système est tenue à jour par son détenteur et revue à chaque avis conforme, homologation ou audit qui le concerne | Revue |
| `EXI-03` | Doit | Un système n'est désigné implémentation de référence d'une brique qu'après la mesure de sa couverture, exigence par exigence, dans la pièce 6 du dossier de brique | Revue |
| `EXI-04` | Doit | Tout écart relevé sur une exigence « doit » figure dans la trajectoire de mise en conformité du système | Audit |
| `EXI-05` | Doit | Un nouveau projet vérifie à l'état des lieux qu'aucun système en service ne remplit déjà la fonction qu'il prévoit de construire ; à défaut, il le justifie dans sa demande d'avis conforme | Revue |
| `EXI-06` | Devrait | L'état des lieux est publié sur le portail de la TOGOSTACK, à l'exception des informations dont la publication nuirait à la sécurité des systèmes | Revue |
