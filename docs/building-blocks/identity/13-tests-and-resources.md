# 13. Tests et ressources — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Une installation est conforme quand toutes les familles de tests passent ; chaque exigence « doit » vérifiée par test appartient à au moins une famille.

| Famille | Ce qui est vérifié | Exigences couvertes |
|---|---|---|
| Contrat | Chaque point d'accès de la section 6 répond selon sa norme ; le jeton porte les champs minimaux | FR-01 à FR-03, FR-05 à FR-08, FR-11, FR-20, FR-26 |
| Délégation | Jeton délégué délivré, borné et tracé ; chaîne conservée pour un sous-agent | FR-13 à FR-19, FR-28, FR-29 |
| Refus | Ce qui doit être refusé l'est : agent hors périmètre, droits élargis, jeton échu, mauvais destinataire, habilitation retirée | FR-09, FR-15 à FR-17, FR-21, CFR-03, CFR-04, FR-27 |
| Résilience | Coupure du niveau national, bascule, reprise sans perte de journal ; temps de délivrance mesuré | CFR-01, CFR-02, FR-22, CFR-06 |
| Preuve | Chaque authentification et chaque délégation se retrouvent dans le journal, avec l'usager et l'acteur | FR-25, CFR-05, FR-30 |
| Cycle de vie | Un départ ou une mutation dans l'annuaire source retire les accès dans le délai fixé | FR-23 |

Douze tests décisifs. Ils suffisent à dire si la délégation fonctionne comme prévu.

| Test | Scénario | Résultat attendu |
|---|---|---|
| T-01 | Un agent inscrit demande un jeton délégué avec le jeton valide d'un usager | Jeton délivré ; il nomme l'usager et l'agent |
| T-02 | Le même agent demande un droit que l'usager n'a pas | Refus |
| T-03 | L'agent demande une brique absente de son périmètre au registre | Refus, journalisé |
| T-04 | Un agent non inscrit au registre demande un jeton délégué | Refus |
| T-05 | Le jeton délégué est présenté à une autre brique que sa destinataire | Refus par cette brique |
| T-06 | Un sous-agent demande plus de droits que son parent | Refus ; la chaîne figure dans le journal |
| T-07 | L'usager se déconnecte pendant qu'un agent travaille pour lui | Le jeton délégué est refusé à la vérification. Les délégations de session sont refusées à la vérification suivante ; une tâche explicitement déléguée continue |
| T-08 | Un agent planifié tente d'obtenir un jeton au nom d'une personne | Refus |
| T-09 | L'habilitation d'un tiers est retirée | Plus aucun jeton délivré à ses utilisateurs ni à son système |
| T-10 | Le niveau national est coupé, en profil Standard | L'agent public accède encore à ses briques locales |
| T-11 | Un jeton délégué lié à la clé d'un agent est présenté par un autre détenteur | Refus |
| T-12 | Une brique introspecte le jeton d'un tiers dont l'habilitation vient d'être retirée | Refus |

Les exigences vérifiées par audit (FR-10, FR-12, FR-24, CFR-05, CFR-07 ) et par revue (FR-04, CFR-01) ne font pas l'objet de tests automatisés. La suite complète relève du livrable F2.

## Points ouverts

Neuf points empêchent de passer la brique en état « Candidate » ; les trois premiers figuraient déjà parmi les décisions ouvertes du cadre v0.1.

☐ Lien avec l'e-ID. Confirmer avec son opérateur par quel protocole l'e-ID authentifie un citoyen pour la brique, et quels attributs elle transmet.

☐ Administrations sans annuaire. Désigner l'exploitant de l'annuaire national hébergé prévu par FR-03.

☐ Jeton à travers le RSIA. Tester que le jeton d'un usager, et un jeton délégué, traversent intacts le serveur de sécurité.

☐ Maturité de la délégation. Décider si le pilote peut s'appuyer sur une fonction de Keycloak en préversion, et à quelle condition un service au public le pourra.

☐ Niveaux de garantie. L'échelle faible, substantiel, élevé est proposée ; dire quel niveau exige chaque classe de données, et à quel niveau correspond l'e-ID.

☐ Citoyens sans e-ID et représentation. Dire comment s'authentifie une personne sans e-ID, et comment une personne agit pour une autre ou pour une entreprise. Ce point conditionne l'ouverture au public tant que l'enrôlement à l'e-ID n'est pas général.

☐ Champs propres du jeton. Arrêter le nom et les valeurs de tg_population, tg_org et tg_territoire avec la brique Autorisations.

☐ Valeurs chiffrées. Fixer les durées de vie, le seuil de blocage, la durée de conservation et le temps de délivrance (CFR-03 à CFR-06).

☐ Tâches longues des agents IA. Fixer la durée maximale d'une délégation explicite (FR-28).

## Enseignements pour le gabarit

Le gabarit tient : les treize sections ont pu être remplies sans en forcer aucune. L'exercice suggère quatre retouches au cadre de spécification.

| Constat | Retouche proposée |
|---|---|
| Les dépendances envers d'autres briques n'avaient pas de place | Les rendre obligatoires dans la section 1 |
| Toutes les interfaces de la brique sont déjà définies par des normes publiques | Assouplir ARC-01 : « décrite en OpenAPI, ou par renvoi à une norme publique » |
| Le produit de référence ne couvre pas toutes les exigences au même degré | Exiger en section 12 un tableau de maturité, exigence par exigence |
| Certaines fonctions doivent rester interdites aux agents | Exiger en section 7 la liste des fonctions fermées aux agents |

## Réserves et sources

Cette spécification est une proposition. Aucune exigence n'a été relue par l'ANCy, l'opérateur de l'e-IDl'ANID ou les équipes qui exploitent Keycloak.

Les RFC citées sont à relire par l'équipe sécurité avant l'état « Candidate ».

L'état des fonctions de Keycloak évolue à chaque version ; le tableau de la section 12 est à recontrôler avant toute décision.

Sources consultées :

Keycloak 26.8.0, notes de version

Keycloak 26.2, échange de jeton standard

Keycloak, guide de l'assertion d'identité pour MCP

Keycloak 26.5, propagation d'identité entre domaines

RFC 8693, OAuth 2.0 Token Exchange

TOGOSTACK, cadre de spécification et exigences transversales v0.1

Cadre de référence des spécifications v0.1 du 20 novembre 2026

RFC 9700, bonnes pratiques de sécurité d'OAuth 2.0

RFC 8707, indicateurs de ressource ; RFC 9728, métadonnées de ressource protégée

RFC 9449, preuve de possession (DPoP) ; RFC 7800, liaison d'un jeton à une clé

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
