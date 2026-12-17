# Cadre de spécification (B4)

> **Identifiant :** `togostack-cadre` · **Livrable :** B4 du catalogue · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` (rédigé le 26 novembre 2026 ; non validé) · **Disponibilité :** `Documentée`

## En bref

Le cadre de spécification fixe la façon d'écrire toute spécification de la TOGOSTACK : types de documents, identifiants, niveaux et portée des exigences, modes de vérification, vagues d'application, versionnement, cycle de vie à six états et gabarit commun d'une brique en treize sections.

## 1. Types de documents et identifiants

| Type | Forme de l'identifiant | Exemple | Rôle |
|---|---|---|---|
| Cadre | `togostack-cadre` | `togostack-cadre` | Règles d'écriture de ce document |
| Exigences transversales | `togostack-cfr`, `togostack-cfr-[thème]` | `togostack-cfr-ia` | Ce que toute brique respecte |
| Brique | `togostack-bb-[nom]` | `togostack-bb-identite` | Fonction réutilisable et ses interfaces |
| Extension sectorielle | `togostack-ext-[secteur]` | `togostack-ext-sante` | Règles propres à un secteur |
| Cas d'usage | `togostack-uc-[nom]` | `togostack-uc-courrier` | Parcours combinant des briques |

**Règles de nommage :** minuscules, sans accent, avec tirets ; le nom désigne une fonction et jamais un produit (`togostack-bb-identite`, jamais `togostack-bb-keycloak`) ; un chiffre précédé d'un tiret est réservé à la version (`togostack-bb-identite-1.2.0`) ; une exigence se cite par `[identifiant]#[REF]` (`togostack-cfr#SEC-03` ou `togostack-cfr-0.1.0#SEC-03`). Ces formes transposent `govstack-bb-[nom]` et `govstack-cfr-[thème]` avec ajout des types extension et cas d'usage.

## 2. Exigences : numérotation, niveaux, portée et vérification

Une exigence énonce une seule obligation, en une phrase, avec son mode de vérification.

### Niveaux

| Niveau | Sens | Équivalent GovStack |
|---|---|---|
| **Doit** | Obligation, opposable une fois publiée ; s'en écarter exige une dérogation écrite | `REQUIRED` |
| **Devrait** | Recommandation ; écart autorisé si justifié dans le rapport de conformité | `RECOMMENDED` |
| **Peut** | Option ; aucune justification demandée | `OPTIONAL` |
| **Sans objet** | Ne s'applique pas dans un profil ou une extension donnés, par décision écrite | `INAPPLICABLE` |

### Portée d'héritage

| Portée | Ce qu'une brique ou une extension sectorielle peut faire |
|---|---|
| **Intangible** | Rien : l'exigence s'applique telle quelle (par défaut pour les `Doit` de Sécurité et d'IA) |
| **Extensible** | La durcir (`Devrait` → `Doit`, ou valeur plus stricte) — portée par défaut hors Sécurité/IA `Doit` |
| **Remplaçable** | La remplacer ou la déclarer sans objet en citant l'exigence d'origine (uniquement si explicitement indiqué) |

### Numérotation et vérification

- Référence : préfixe de 3 lettres + numéro (`SEC-03`), sans jamais réattribuer un numéro retiré. Dans une brique : `FR` pour les exigences fonctionnelles, `CFR` pour les exigences transversales propres.
- Vérification : **Test** (test automatisé public), **Revue** (examen documentaire par le régulateur), **Audit** (contrôle sur installation, avec l'ANCy pour la sécurité et l'IPDCP pour les données personnelles). Toute exigence `Doit` d'une brique doit avoir au moins un test ou une preuve associée.

### Vagues d'application aux systèmes en production

Un système nouveau respecte toutes les exigences `Doit` dès sa mise en service. Pour un système en production : `V0` dès la publication, `V1` douze mois après, `V2` vingt-quatre mois après (selon la trajectoire `F11`).

| Thème | Vague par défaut | Exceptions proposées |
|---|---|---|
| Sécurité (`SEC`) | `V0` | `SEC-06` et `SEC-13` en `V1` |
| Contrat natif IA (`IA`, `AGT`) | `V0` | Aucune (vise des systèmes nouveaux) |
| Architecture (`ARC`) | `V1` | `ARC-12` et `ARC-13` en `V2` |
| Données (`DAT`) | `V1` | `DAT-02`, `DAT-03`, `DAT-05`, `DAT-11`, `DAT-14` en `V2` |
| Qualité (`QUA`) | `V1` | `QUA-05` et `QUA-08` en `V2` |
| Déploiement (`DEP`) | `V2` | Les profils n'existent pas encore pour l'existant |

## 3. Versions et cycle de vie

Numérotation sémantique `Majeur.Mineur.Correctif` reprise de GovStack (une exigence n'a pas de version propre ; si elle change, tout le document change de version) et six états détaillés dans le [Processus de spécification (A3)](../overview/specification-process.md) (`Proposition`, `Projet`, `Candidate`, `Publiée`, `Dépréciée`, `Retirée`).

## 4. Gabarit d'une spécification de brique (13 sections)

Dix sections proviennent du gabarit GovStack et trois sont ajoutées pour les agents IA, les profils et l'implémentation de référence.

| N° | Section | Contenu attendu | Origine |
|---|---|---|---|
| 1 | Titre et description | Identifiant, version, état, résumé, périmètre, hors périmètre, dépendances | GovStack |
| 2 | Historique des versions | Version, contributeurs, commentaire, mention « cassant » ou « non cassant » | GovStack |
| 3 | Terminologie | Uniquement les termes propres à la brique (renvoi au glossaire A5 pour le reste) | GovStack |
| 4 | Fonctions clés | Capacités indépendantes de tout produit (`KF`), valeur, acteurs, limites | GovStack |
| 5 | Exigences fonctionnelles | Obligations numérotées `FR`, reliées à une `KF`, avec niveau et vérification | GovStack |
| 6 | Interfaces de service | Points d'accès minimaux en OpenAPI (ou norme publique), codes d'erreur, exigences liées | GovStack |
| 7 | Interface pour les agents | Connecteur MCP (outils, effets, droits), carte A2A si agent hébergé, fonctions fermées aux agents | Ajout national |
| 8 | Exigences transversales propres | Extensions ou remplacements de `togostack-cfr` uniquement (aucun doublon) | GovStack |
| 9 | Structures de données | Modèle minimal, champs obligatoires, validation, lien au modèle commun | GovStack |
| 10 | Enchaînements | Parcours nominaux de bout en bout, échecs, reprise et traces | GovStack |
| 11 | Variantes par profil | Comportement en Hébergé, Standard, Confidentiel, Périphérie et variante embarquée | Ajout national |
| 12 | Implémentation de référence | Produit, version, configuration, script, tableau de maturité (section informative, aucune exigence) | Ajout national |
| 13 | Tests et autres ressources | Chaque `Doit` relié à un test ou preuve ; guides, cas d'usage, décisions | GovStack |

### Retouches proposées suite à l'épreuve sur la brique Identité (`v0.1`)

La rédaction de `togostack-bb-identite` a suggéré quatre ajustements au gabarit B4 (à valider par le comité) : rendre les dépendances obligatoires en section 1 ; assouplir `ARC-01` (« décrite en OpenAPI, ou par renvoi à une norme publique ») ; exiger en section 12 un tableau de maturité exigence par exigence ; exiger en section 7 la liste des fonctions fermées aux agents IA.

## Choix de méthode à confirmer (`B4 v0.1`)

- Forme des identifiants et références d'exigence (`§ 1.1`).
- Caractère intangible par défaut des `Doit` de sécurité et d'IA (`§ 1.2`, `DA-13`).
- Six états du cycle de vie et instance compétente (`§ 1.3`, `DA-11`).
- Cantonnement des noms de produits à la section 12 informative (`§ 1.4`, `DA-14`).
