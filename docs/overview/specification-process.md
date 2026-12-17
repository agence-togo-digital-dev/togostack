# Processus de spécification (A3)

> **Identifiant :** `togostack-processus` · **Livrable :** A3 du catalogue · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` (rédigé le 14 décembre 2026 ; non validé) · **Disponibilité :** `Documentée`

## En bref

Le processus de spécification décrit comment une spécification de la TOGOSTACK naît, est rédigée, relue, éprouvée, publiée, dépréciée et retirée. Il complète le chapitre versionnement du [Cadre de spécification (B4)](../architecture/specification-framework.md) et s'articule avec le [Guide de contribution (A4)](contributing.md) et la [Charte de gouvernance (A2)](governance.md).

Une spécification passe par **six états**. Seul l'état **`Publiée`** rend une version opposable aux projets et aux marchés publics, par l'acte de publication signé par le régulateur (`H2`). Trois garanties s'appliquent partout : une version publiée n'est jamais modifiée (`PRO-02`), aucun texte ne devient opposable sans revue ni épreuve réelle (`PRO-08`), et toute version majeure dépréciée reste servie au moins douze mois (`PRO-17`).

## Objet et champ d'application

Le processus s'applique à tous les types de spécification définis par [B4](../architecture/specification-framework.md) (cadre, exigences transversales, briques, extensions sectorielles, cas d'usage) ainsi qu'aux livrables créant des obligations (comme la charte de gouvernance `A2`). Les guides sans obligations sont validés selon `A2` sans passer par l'état `Candidate`.

## Quatre principes et règles générales (`PRO-01` à `PRO-03`)

- **Une source unique** : le texte de référence est celui du dépôt de référence (`G1`) ; le portail et les documents en sont tirés.
- **Une version publiée ne change plus** : toute modification, même d'une coquille, produit une nouvelle version.
- **Pas de rupture sans préavis** : note de migration et maintien de la version précédente.
- **Tout est tracé** : propositions, commentaires, réponses et décisions datés et publics (sauf exceptions prévues en `A2`).

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PRO-01` | Doit | Le texte de référence d'une spécification est celui du dépôt de référence ; toute autre forme en est tirée | Revue | Catalogue |
| `PRO-02` | Doit | Une version publiée n'est jamais modifiée ; tout changement produit une nouvelle version | Audit | Nouveau |
| `PRO-03` | Doit | L'état et la version d'une spécification figurent en tête de chacune de ses pages, en ligne ou imprimées | Revue | Nouveau |

## Le cycle de vie à six états

Un état s'attache à une version précise : une spécification peut avoir une version `Publiée` et, en parallèle, la suivante en `Projet`.

| État | Sens | Numéro de version | Opposable | Qui décide d'y entrer |
|---|---|---|---|---|
| **Proposition** | Besoin décrit ; aucun texte rédigé | Aucun | Non | Tout contributeur (dépôt libre) |
| **Projet** | Rédaction par le groupe de travail | `0.x.y` (création) ou `<cible>-projet.n` (évolution) | Non | Comité d'architecture |
| **Candidate** | Texte complet, relu et testé sur Sandbox ou pilote | `<cible>-candidate.n` | Non | Comité d'architecture |
| **Publiée** | Version citée par l'acte de publication (`H2`) | `1.0.0` ou supérieur | Oui (à sa date d'effet) | Régulateur |
| **Dépréciée** | Remplacée par une version plus récente | Inchangé | Oui, jusqu'à sa date de fin | Régulateur |
| **Retirée** | Ne peut plus fonder une conformité ; reste aux archives | Inchangé | Non | Régulateur |

![Cycle de vie à six états d'une spécification TOGOSTACK](assets/a3-lifecycle.png)

```mermaid
flowchart LR
    P["Proposition<br/>(aucune version)"] -->|accepte| PR["Projet<br/>(0.x.y / -projet.n)"]
    P -.->|refuse| CS["Classée sans suite"]
    PR -.->|abandon| CS
    PR -->|déclare| C["Candidate<br/>(-candidate.n)"]
    C -->|renvoi en projet| PR
    C -->|publie| PU["Publiée<br/>(>= 1.0.0, opposable)"]
    PU -->|nouvelle version| PU
    PU -->|déprécie| D["Dépréciée<br/>(>= 12 mois)"]
    D -->|retire| R["Retirée<br/>(archives)"]
    PU -->|retrait anticipé défaut grave| R
```

### Transitions d'un état à l'autre

| Passage | Conditions et pièces | Qui demande | Qui décide |
|---|---|---|---|
| Dépôt → Proposition | Description du besoin, périmètre, briques touchées, équivalent GovStack, existant | Contributeur | Dépôt libre |
| Proposition → Projet | Pas de double emploi ; mandat, échéance, groupe de travail et rapporteur fixés | Secrétariat | Comité d'architecture |
| Proposition / Projet → Classé sans suite | Besoin couvert, hors champ, disparu ou groupe bloqué ; décision motivée | Secrétariat ou rapporteur | Comité d'architecture |
| Projet → Candidate | Gabarit respecté, revues et réponses au registre, tests reliés aux « doit », rapport Sandbox/pilote, note de migration si majeure | Rapporteur | Comité d'architecture |
| Candidate → Projet | Défaut révélé obligeant à modifier une exigence | Rapporteur, cellule de conformité ou membre | Comité d'architecture |
| Candidate → Publiée | Avis ANCy/ANID/IPDCP rendus si concernées, notes de version prêtes, date d'effet et vagues recommandées | Comité d'architecture | Régulateur (acte `H2`) |
| Publiée → Dépréciée | Version plus récente publiée ; date de fin fixée | Comité d'architecture | Régulateur |
| Dépréciée → Retirée | Date de fin atteinte | Secrétariat | Régulateur |
| Publiée / Dépréciée → Retirée par anticipation | Défaut grave (faille sans correctif, illégalité, impossibilité) et mesures transitoires | Comité ou cellule de conformité | Régulateur |

### Délais (`PRO-04` à `PRO-08`)

| Étape | Délai |
|---|---|
| Examen d'une proposition complète | Au plus tard à la deuxième séance du comité qui suit son dépôt |
| Version corrective | Revue de forme seule ; publication avec l'acte suivant |
| Avis ANCy, ANID ou IPDCP | Demandé dès que le texte est complet, rendu avant l'état `Candidate` |
| Entre acte de publication et date d'effet | Fixé par l'acte pour informer administrations et acheteurs |
| Maintien d'une version majeure dépréciée | Douze mois au moins après la publication de la suivante (`DA-05`) |
| Correctif de sécurité urgent | Sans attendre le comité, qui confirme à la séance suivante |

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PRO-04` | Doit | Chaque passage d'un état à un autre est décidé par l'instance que désigne la charte de gouvernance et inscrit au registre des décisions (A7) | Revue | Charte |
| `PRO-05` | Doit | Une proposition complète est examinée par le comité au plus tard à la deuxième séance qui suit son dépôt | Revue | Nouveau |
| `PRO-06` | Doit | Une proposition refusée ou un projet abandonné est classé sans suite par une décision motivée | Revue | Nouveau |
| `PRO-07` | Doit | Le comité ne déclare un texte Candidate qu'une fois chaque commentaire des revues inscrit au registre avec sa réponse | Revue | Charte |
| `PRO-08` | Doit | Le comité ne déclare un texte Candidate qu'au vu d'un rapport de test sur la GovTech Sandbox ou sur un pilote | Revue | Cadre ; charte (`GOV-10`) |

## Les six revues et le traitement des commentaires (`PRO-09` à `PRO-11`)

| Revue | Qui | Quand | Ce qu'elle vérifie |
|---|---|---|---|
| **Revue de forme** | Secrétariat | Chaque version de travail | Gabarit B4, identifiants, aucun produit hors section 12, aucun doublon `togostack-cfr`, termes au glossaire `A5` |
| **Revue par les pairs** | Groupes des briques voisines | Pendant la rédaction | Cohérence des interfaces et dépendances |
| **Revue de testabilité** | Cellule de conformité | Avant `Candidate` | Exigences vérifiables ; chaque `Doit` relié à un test ou une preuve |
| **Revues spécialisées** | ANCy, ANID, IPDCP | Dès que le texte est complet | Respect des règles sécurité, e-ID, loi n° 2019-014 |
| **Épreuve** | Opérateur GovTech Sandbox ou pilote | Avant `Candidate` | Fonctionnement réel et rapport de test |
| **Revue d'architecture** | Comité d'architecture | Avant `Candidate` et `Publiée` | Cohérence d'ensemble de la TOGOSTACK |

Suites données au registre des commentaires : `Accepté`, `Accepté en partie`, `Refusé`, `Reporté`, `Hors champ`.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PRO-09` | Doit | Chaque commentaire est inscrit au registre des commentaires de la version, avec sa réponse et la suite donnée | Revue | Charte (`GOV-20`) |
| `PRO-10` | Doit | La cellule de conformité confirme, avant l'état Candidate, que chaque exigence « doit » est reliée à un test ou à une preuve | Revue | Cadre |
| `PRO-11` | Doit | Un texte qui touche à la sécurité, à l'identité fondamentale ou aux données personnelles est soumis à l'ANCy, à l'ANID ou à l'IPDCP dès qu'il est complet | Revue | Charte (`GOV-11`) |

## Versionnement, notes de migration et dépendances (`PRO-12` à `PRO-16`)

Numérotation sémantique `majeur.mineur.correctif` (alignée sur [B4 § 1.3](../architecture/specification-framework.md)) :
- **Majeur** : changement cassant (ajout/retrait/réécriture d'un `Doit`, interface modifiée, migration de données) — note de migration obligatoire.
- **Mineur** : ajout compatible (`Devrait` ou `Peut`, précision, valeur supplémentaire).
- **Correctif** : correction sans effet visible (coquille, référence, exemple).
- **Versions de travail** : `0.x.y` (première rédaction), puis `<cible>-projet.n` et `<cible>-candidate.n` (ex. `1.1.0-projet.1`, `1.1.0-candidate.1`, `2.0.0-projet.3`).
- **Exemples tirés d'Identité** : mise à jour de référence (`1.0.0 → 1.0.1`), recommandation `Devrait` (`1.0.1 → 1.1.0`), niveau de garantie ajouté (`1.1.0 → 1.2.0`), passage en `Doit` ou changement du champ `act` (`1.2.0 → 2.0.0`).

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PRO-12` | Doit | Le chiffre de version qui change est choisi selon les règles du cadre ; en cas de doute, le plus élevé est retenu | Revue | Cadre |
| `PRO-13` | Doit | Une version de travail porte un numéro 0.x.y, ou un suffixe « -projet.n » ou « -candidate.n » | Test | Nouveau |
| `PRO-14` | Doit | Toute version majeure est publiée avec une note de migration | Revue | GovStack ; cadre |
| `PRO-15` | Doit | Une spécification déclare la version exacte de chaque spécification dont elle dépend ou qu'elle étend | Revue | GovStack |
| `PRO-16` | Doit | Chaque version publiée a ses notes de version | Revue | Catalogue |

## Compatibilité, marchés publics, avis et correctifs (`PRO-17` à `PRO-26`)

- **Coexistence** : version majeure dépréciée servie au moins 12 mois (`DA-05` / `ARC-05`).
- **Vagues V0/V1/V2** : comptées depuis la date d'effet de la version ayant introduit l'exigence ; un système existant suit sa trajectoire `F11`.
- **Marchés, avis et certifications** : un marché en cours reste sur la version du dossier de consultation ; un nouveau dossier cite la dernière version publiée (sauf extension motivée) ; un avis conforme ou une certification reste valable jusqu'à la date de fin de la version visée ; un retrait anticipé pour défaut grave déclenche un réexamen prioritaire.
- **Cas particuliers** : correctif de sécurité urgent (signalement confidentiel → ANCy → test Sandbox → publication → confirmation comité → divulgation après correction), extension sectorielle par un ministère (`PRO-25`), reprise d'une spécification GovStack (`PRO-24`), reprise des projets antérieurs (B4/B5/B6, Identité, Médiateur), non-réutilisation d'identifiants (`PRO-26`).

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PRO-17` | Doit | Une version majeure dépréciée reste valable et servie au moins douze mois après la publication de la version qui la remplace, sauf retrait pour défaut grave | Audit | Cadre (`ARC-05`) |
| `PRO-18` | Doit | Une version ne devient opposable que par l'acte de publication, qui fixe sa date d'effet | Revue | Charte (`GOV-09`) |
| `PRO-19` | Doit | L'acte de publication fixe la date de fin de toute version qu'il déprécie | Revue | Nouveau |
| `PRO-20` | Doit | Une nouvelle version ne modifie pas l'échéance d'une exigence restée inchangée | Revue | Nouveau |
| `PRO-21` | Doit | Un nouveau dossier de consultation cite la dernière version publiée, sauf extension motivée d'un système existant | Audit | Nouveau |
| `PRO-22` | Doit | Un correctif de sécurité publié en urgence est testé sur la GovTech Sandbox avant sa publication, et confirmé par le comité à sa séance suivante | Revue | Charte (`GOV-13`) |
| `PRO-23` | Doit | Le détail d'une faille corrigée en urgence n'est publié qu'après la correction des systèmes touchés | Audit | Charte |
| `PRO-24` | Doit | Une spécification reprise de GovStack cite la version exacte de la spécification GovStack qu'elle complète | Revue | GovStack |
| `PRO-25` | Doit | Une extension sectorielle cite chaque exigence transversale qu'elle durcit, complète ou remplace | Revue | Cadre |
| `PRO-26` | Doit | Un identifiant retiré n'est jamais attribué à une autre spécification | Revue | Cadre |

## Fonctionnement attendu du dépôt de référence G1 (`PRO-27` à `PRO-30`)

> **Statut de mise en œuvre :** la présente description reflète l'architecture cible attendue de `G1` selon `A3 § 8` ; la chaîne automatisée d'étiquetage et de publication depuis les tags autorisés vers le portail officiel reste à vérifier et à mettre en production (aucun tag officiel ni acte de publication n'est créé à ce stade).

- **Source unique en Markdown** : chaque changement passe par une demande de modification relue avant intégration (`PRO-27`), selon les modèles du [Guide de contribution (A4)](contributing.md).
- **Étiquetage des versions** : chaque version est marquée par un tag `<identifiant>-<version>`, par exemple `togostack-bb-identite-1.0.0` (`PRO-28`).
- **Séparation éditoriale / canal officiel** : la branche de travail (prévisualisation éditoriale) est distincte du canal officiel ; le portail officiel est produit de manière reproductible à partir des étiquettes des versions publiées après signature de l'acte `H2`, avec accès permanent aux archives y compris les versions retirées (`PRO-29`, `PRO-30`). Si Git Sync suit une branche de publication, celle-ci doit être générée exclusivement depuis les tags autorisés.

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PRO-27` | Doit | Chaque changement d'un texte passe par une demande de modification, relue avant son intégration | Test | Charte |
| `PRO-28` | Doit | Chaque version est marquée dans le dépôt par une étiquette qui porte son identifiant et son numéro | Test | Nouveau |
| `PRO-29` | Doit | Le texte publié sur le portail est produit à partir de l'étiquette de la version publiée | Test | Nouveau |
| `PRO-30` | Doit | Toute version, même retirée, reste consultable dans les archives du dépôt | Revue | Nouveau |
