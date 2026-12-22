# Modèle commun de données et de connaissance

`togostack-modele-donnees` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Pour qu'une donnée soit réutilisée par une autre administration, ou qu'un agent IA s'appuie sur un document, il faut savoir ce qu'elle est, d'où elle vient, qui en répond, à quel point elle est sensible et jusqu'à quand elle vaut. Le modèle commun le dit de la même façon pour tout le patrimoine de données et de connaissance de l'État.

| Composant | Ce qu'il fixe |
|---|---|
| Fiche de métadonnées | Les informations que porte toute donnée publiée et toute connaissance : titre, producteur, responsable, thème, classification, date, validité, source, licence |
| Taxonomie nationale | Une liste commune de thèmes, pour classer et retrouver les données et la connaissance de toutes les administrations |
| Grille de classification | Quatre niveaux de sensibilité proposés, de Public à Secret, qui déterminent qui lit la donnée, où elle est hébergée et ce qu'un agent IA en fait ; la grille nationale reste à décider (DA-29) |
| Identifiants et données de référence | Les identifiants nationaux, les registres de référence et les nomenclatures communes |
| Niveaux de connaissance | Le niveau de validation d'un contenu dans la base de connaissance : brouillon, validé, de portée générale |

Le modèle ne crée pas de base nationale de données : chaque donnée reste chez l'administration qui la produit (P2). Ce qui remonte au niveau national, ce sont les métadonnées, l'index et la connaissance validée de portée générale.

## Objet et état

Ce document fixe le modèle commun de description, de classement et de classification des données et de la connaissance de la TOGOSTACK.

| Rubrique | Valeur |
|---|---|
| Identifiant proposé | `togostack-modele-donnees` |
| Livrable | B10 du catalogue, Modèle commun de données et de connaissance |
| Version | 1.0.0 |
| État | Publiée |
| S'appuie sur | Exigences transversales (B5, `togostack-cfr`), thème DAT ; principes directeurs (B2, `togostack-principes`), P2 et P6 ; briques Catalogue et gouvernance des données, Base de connaissance fédérée, Registres et référentiels ; loi n° 2019-014 du 29 octobre 2019 relative à la protection des données à caractère personnel |
| Mise à jour | 22 décembre 2026 ; validé (V1) |

Les obligations propres à ce document portent le préfixe MOD ; leur niveau s'écrit en capitales, dans la colonne Niveau et dans l'énoncé. Elles précisent les exigences DAT-01 à DAT-16 des exigences transversales (B5).

La fiche de métadonnées reprend le vocabulaire DCAT (Data Catalog Vocabulary) pour les jeux de données et Dublin Core pour les documents, pour que les catalogues togolais restent lisibles par les outils du marché et compatibles avec les portails de données ouvertes.

## Les notions

### Données, documents et connaissance

Le modèle distingue trois objets, qui ne suivent pas tout à fait les mêmes règles.

| Objet | Définition | Exemple |
|---|---|---|
| Donnée | Une information structurée tenue par un système : un enregistrement, un champ, un jeu de données | L'adresse d'une entreprise au registre du commerce |
| Document | Un contenu rédigé, signé ou non, conservé tel quel | Un arrêté, une attestation, un courrier |
| Connaissance | Un contenu publié pour être consulté par les agents publics, les usagers et les agents IA, découpé et indexé dans la base de connaissance | La fiche « pièces à fournir pour un passeport » |

### Les rôles

Chaque donnée et chaque connaissance ont trois rôles désignés.

| Rôle | Définition |
|---|---|
| Producteur | L'administration qui produit la donnée et en est propriétaire (DAT-01). |
| Responsable données | La personne désignée chez le producteur qui valide la publication d'une connaissance et répond de la qualité d'une donnée (DAT-03). |
| Système maître | Le seul système qui fait foi pour ce type de donnée ; les autres y renvoient ou en tiennent une copie datée (DAT-06). |

## La fiche de métadonnées

### Les champs

Toute donnée publiée au catalogue et toute connaissance publiée dans la base portent la fiche de métadonnées commune (DAT-02).

| Champ | Contenu | Obligatoire | Équivalent DCAT ou Dublin Core |
|---|---|---|---|
| Identifiant | Identifiant stable et unique, jamais réattribué | Oui | dct:identifier |
| Titre | Titre en français ; titres en langues nationales si disponibles | Oui | dct:title |
| Description | Ce que contient la ressource, en quelques phrases | Oui | dct:description |
| Producteur | Administration propriétaire | Oui | dct:publisher |
| Responsable données | Fonction et contact du responsable données | Oui | dcat:contactPoint |
| Thème | Un ou plusieurs thèmes de la taxonomie nationale | Oui | dcat:theme |
| Classification | Niveau de la grille nationale : Public, Interne, Restreint, Secret | Oui | Propre |
| Données personnelles | Oui ou non ; si oui, finalité et base légale du traitement | Oui | Propre |
| Date de publication et de mise à jour | Dates ISO 8601 | Oui | dct:issued, dct:modified |
| Validité | Date de fin de validité ou fréquence de mise à jour | Oui | dct:temporal, dct:accrualPeriodicity |
| Niveau de connaissance | Brouillon, validé ou de portée générale | Pour la connaissance | Propre |
| Source | Système maître ou texte de référence dont la ressource est tirée | Oui | dct:source |
| Couverture territoriale | National, région, préfecture, commune | Si pertinent | dct:spatial |
| Langue | Langues disponibles | Oui | dct:language |
| Licence | Conditions de réutilisation ; licence ouverte pour une donnée publique | Pour une donnée publique | dct:license |
| Durée de conservation | Durée et sort final : versement aux archives ou destruction | Oui | Propre |

### Les champs propres

Quatre champs n'existent pas dans DCAT ni Dublin Core : la classification, les données personnelles, le niveau de connaissance et la durée de conservation. Ils sont publiés dans un espace de noms propre à la TOGOSTACK, préfixé tg, pour ne jamais entrer en collision avec un champ normalisé.

## La taxonomie nationale

### Les thèmes de premier niveau

La taxonomie classe les données et la connaissance par thème de l'action publique ; elle sert à chercher, à filtrer et à orienter un agent IA vers le bon corpus. Quinze thèmes de premier niveau sont proposés.

| N° | Thème | Exemples de sous-thèmes |
|---|---|---|
| 1 | Identité et état civil | Naissance, mariage, décès, nationalité, pièces d'identité |
| 2 | Famille et action sociale | Aides sociales, protection de l'enfance, personnes handicapées |
| 3 | Santé | Soins, couverture maladie, établissements, médicaments, vaccination |
| 4 | Éducation et formation | Scolarité, examens, diplômes, bourses, formation professionnelle |
| 5 | Travail et emploi | Emploi public, sécurité sociale, retraite, droit du travail |
| 6 | Entreprises et commerce | Création d'entreprise, registres, autorisations, commerce extérieur |
| 7 | Fiscalité et finances publiques | Impôts, douanes, budget, marchés publics |
| 8 | Agriculture, élevage et pêche | Exploitations, intrants, filières, prix, aides agricoles |
| 9 | Foncier, urbanisme et logement | Titres fonciers, cadastre, permis de construire |
| 10 | Transports et mobilité | Permis de conduire, immatriculation, voyages |
| 11 | Environnement et énergie | Eau, forêts, électricité, climat |
| 12 | Justice et sécurité | Casier judiciaire, procédures, sécurité civile |
| 13 | Collectivités territoriales | Communes, régions, services locaux |
| 14 | Institutions et administration | Organisation de l'État, textes officiels, Journal officiel, agents publics |
| 15 | Numérique et télécommunications | Services numériques, identité numérique, données ouvertes |

### La tenue de la taxonomie

Les sous-thèmes sont proposés par les administrations et validés par le comité d'architecture ; un thème n'est jamais supprimé, il peut être déclaré obsolète et renvoyer à un autre. La taxonomie est publiée dans un format lisible par machine, SKOS (Simple Knowledge Organization System), avec un identifiant stable par thème.

## La grille de classification

### Les quatre niveaux

Toute donnée et tout document sont classés selon la grille nationale (DAT-04). Le niveau détermine l'accès, l'hébergement et l'usage par un agent IA. La grille ci-dessous est une proposition ; la grille nationale reste à décider (DA-29).

| Niveau | Définition | Exemples | Profil de déploiement |
|---|---|---|---|
| Public | Information destinée à être publiée, sans restriction de réutilisation | Fiches de démarches, textes officiels, données ouvertes | Tous |
| Interne | Information de travail de l'administration, sans donnée personnelle sensible ; sa divulgation gênerait sans nuire gravement | Notes de service, procédures internes, statistiques non publiées | Tous |
| Restreint | Données personnelles, données sensibles au sens de la loi n° 2019-014, secrets protégés par la loi ; sa divulgation porterait atteinte à une personne ou à l'État | Dossiers d'usagers, données de santé, données fiscales | Tous ; chiffré au repos, hébergé au Togo |
| Secret | Information classifiée au titre de la défense ou de la sécurité nationale | Documents classifiés | Confidentiel uniquement |

### Ce que chaque niveau permet

| Règle | Public | Interne | Restreint | Secret |
|---|---|---|---|---|
| Lecture | Tous | Agents publics habilités | Selon les droits, au cas par cas | Personnes habilitées, dans l'installation |
| Hébergement | Libre | Au Togo de préférence | Au Togo (DAT-12) | Installation isolée |
| Chiffrement au repos | Non exigé | Recommandé | Exigé (SEC-06) | Exigé |
| Envoi à un modèle par la passerelle nationale | Oui | Oui | Oui, si le modèle est hébergé au Togo ou sous contrat de non-réutilisation | Non : passerelle locale |
| Remontée au niveau national de la connaissance | Oui, si de portée générale | Oui, au sein de l'administration et des administrations habilitées | Index sans contenu | Non |

### Le classement

Le producteur classe chaque ressource à sa création ; en cas de doute, il retient le niveau le plus élevé. Un ensemble qui agrège des ressources prend le niveau le plus élevé de ses composants, sauf si l'agrégation est anonymisée. Par exemple, un tableau qui croise les dossiers de bourses de l'université de Lomé avec les revenus déclarés à l'Office togolais des recettes (OTR) prend le niveau Restreint. Le déclassement est une décision écrite du producteur.

## Identifiants et données de référence

### Les identifiants nationaux

Les échanges utilisent les identifiants nationaux quand ils existent (DAT-16), pour qu'une personne ou une organisation soit reconnue de la même façon par toutes les administrations.

| Objet | Identifiant | Registre de référence |
|---|---|---|
| Personne physique | Identifiant de l'e-ID | e-ID, opéré par l'Agence nationale d'identification (ANID) |
| Entreprise | Numéro d'immatriculation | Registre des entreprises |
| Administration | Code de l'administration au médiateur d'échange | Annuaire du médiateur |
| Lieu | Code géographique officiel ; coordonnées en WGS 84 | Référentiel géographique national |
| Démarche | Identifiant de la démarche au guichet | Catalogue des démarches du guichet national des démarches administratives digitalisées (GNDAD) |

### Les registres de référence

Une donnée de référence, comme l'état civil, l'adresse d'une entreprise ou la liste des communes, est lue dans son registre de référence par le médiateur d'échange (DAT-07). Une copie locale est permise si elle est datée, rafraîchie à une fréquence déclarée et jamais modifiée localement. Les registres sont décrits par la brique Registres et référentiels.

### Les nomenclatures communes

Les listes de valeurs partagées, comme les pays, les langues, les devises, les professions ou les codes géographiques, sont publiées une fois au catalogue, avec leur source et leur version. Une norme internationale est reprise quand elle existe : ISO 3166 pour les pays, ISO 639 pour les langues, ISO 4217 pour les devises.

## La connaissance

### Les niveaux de connaissance

Un contenu de la base de connaissance passe par trois niveaux ; seul un contenu validé peut fonder la réponse d'un agent IA (AGT-05, AGT-07).

| Niveau | Sens | Qui décide |
|---|---|---|
| Brouillon | Le contenu est en rédaction ; il n'est visible que de ses auteurs | L'auteur |
| Validé | Le responsable données du producteur a validé le contenu ; il peut être servi aux agents publics, aux usagers et aux agents IA de l'administration | Le responsable données |
| De portée générale | Le contenu validé concerne d'autres administrations ou tous les usagers ; il remonte au niveau national | Le responsable données, avec l'accord du gestionnaire de la base nationale |

### La fédération

La base de connaissance est fédérée : chaque administration tient sa propre base, et le niveau national tient l'index et la connaissance de portée générale (DAT-11, DAT-14). Quand une norme nationale et une règle locale se contredisent, la norme nationale s'impose (DAT-15) ; la règle locale est signalée à son producteur pour correction.

### La citation des sources

Chaque fragment indexé garde le lien vers sa ressource d'origine, sa date, son niveau et son producteur. Un agent IA qui s'en sert cite ces éléments dans sa réponse. Un contenu dont la validité est échue n'est plus servi.

## Règles du modèle

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| MOD-01 | DOIT | Toute ressource publiée DOIT porter les champs obligatoires de la fiche de métadonnées commune. | Test | DAT-02 |
| MOD-02 | DOIT | Un champ propre à la TOGOSTACK DOIT être publié dans l'espace de noms tg. | Test | Nouveau |
| MOD-03 | DOIT | Toute ressource DOIT être rattachée à au moins un thème de la taxonomie nationale. | Test | DAT-02 |
| MOD-04 | DOIT | La taxonomie DOIT être publiée en SKOS, avec un identifiant stable par thème. | Revue | Nouveau |
| MOD-05 | DOIT | Toute ressource DOIT être classée selon les quatre niveaux de la grille nationale, au niveau le plus élevé en cas de doute. | Revue | DAT-04 |
| MOD-06 | DOIT | Un ensemble qui agrège des ressources DOIT prendre le niveau le plus élevé de ses composants, sauf agrégation anonymisée. | Revue | Nouveau |
| MOD-07 | NE DOIT PAS | Une ressource de niveau Secret NE DOIT PAS être traitée hors du profil Confidentiel. | Audit | DEP-06 |
| MOD-08 | NE DOIT PAS | Une ressource de niveau Restreint NE DOIT PAS être envoyée à un modèle qui n'est ni hébergé au Togo ni couvert par un contrat de non-réutilisation. | Audit | AGT-14 |
| MOD-09 | DOIT | Une copie locale d'une donnée de référence DOIT être datée, rafraîchie à une fréquence déclarée et jamais modifiée localement. | Revue | DAT-07 |
| MOD-10 | DOIT | Une nomenclature commune DOIT être publiée une fois au catalogue, avec sa source et sa version, en reprenant la norme internationale quand elle existe. | Revue | Nouveau |
| MOD-11 | NE DOIT PAS | Un contenu qui n'est pas de niveau Validé ou De portée générale NE DOIT PAS fonder la réponse d'un agent IA. | Test | AGT-05 |
| MOD-12 | DOIT | Chaque fragment indexé DOIT garder le lien vers sa ressource d'origine, sa date, son niveau et son producteur. | Test | AGT-07 |
| MOD-13 | NE DOIT PAS | Un contenu dont la validité est échue NE DOIT PAS être servi aux agents IA. | Test | Nouveau |
| MOD-14 | DOIT | Chaque administration DOIT désigner un responsable données, inscrit au catalogue. | Revue | DAT-03 |
