# 6. Interfaces de service — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

La brique n'invente aucune interface : elle expose les points d'accès des normes ouvertes d'identité, ce qui permet de changer de produit sans toucher aux autres briques.

| Point d'accès | Norme | Usage | Exigences liées |
|---|---|---|---|
| Découverte | OpenID Connect Discovery, RFC 8414 | Une brique lit l'adresse des autres points d'accès et des clés | FR-26 |
| Autorisation | OAuth 2.0 (RFC 6749, RFC 9700), OpenID Connect | Connexion d'une personne depuis un navigateur ou une application | FR-01, FR-05, FR-20 |
| Jeton | OAuth 2.0 (RFC 6749, RFC 9700) | Délivrance et renouvellement des jetons | FR-07, FR-08 |
| Échange de jeton | RFC 8693 | Délivrance d'un jeton délégué à un agent IA | FR-13 à FR-17 |
| Métadonnées de ressource | RFC 9728 | Un connecteur MCP désigne la brique comme son serveur d'autorisation | Section 7 |
| Preuve de possession | RFC 9449 (DPoP) | Jeton délégué lié à la clé de l'agent | FR-29 |
| Authentification par certificat | RFC 8705 | Système d'une organisation tierce ; jeton lié au certificat | FR-09 |
| Clés publiques | JWKS | Vérification locale de la signature d'un jeton | FR-26 |
| Informations sur l'usager | OpenID Connect | Attributs autorisés pour la brique appelante | FR-06 |
| Introspection | RFC 7662 | Vérifier qu'un jeton est encore valide | FR-21 |
| Révocation | RFC 7009 | Retirer un jeton ou une délégation | FR-18, FR-21 |
| Fin de session | OpenID Connect, déconnexion initiée par l'application et déconnexion en arrière-plan | Déconnexion propagée | FR-21 |
| Délégations en cours | Propre à la TOGOSTACK | Lister et retirer les délégations d'un usager | FR-18 |

Le fichier OpenAPI de la dernière ligne reste à produire : c'est la seule interface qui n'est pas définie par une norme existante.

Contenu minimal d'un jeton. Toutes les briques lisent ces champs de la même façon.

| Champ | Sens | Présent |
|---|---|---|
| iss | Fournisseur d'identité qui a signé le jeton | Toujours |
| sub | Identifiant stable de l'usager, ou du système s'il n'y a pas d'usager | Toujours |
| aud | Brique destinataire | Toujours |
| exp, iat | Échéance et date de délivrance | Toujours |
| acr | Niveau de garantie de l'authentification : faible, substantiel ou élevé | Si une personne s'est authentifiée |
| act | Agent IA qui agit pour l'usager ; emboîté quand il y a un sous-agent | Jeton délégué |
| cnf | Clé ou certificat auquel le jeton est lié (RFC 7800) | Jeton lié |
| scope | Droits demandés, au plus ceux de l'usager | Toujours |
| tg_population | Agent public, citoyen, tiers, système ou agent IA | Toujours ; champ propre à la TOGOSTACK |
| tg_org | Administration ou organisation tierce de rattachement | Sauf pour un citoyen ; champ propre |
| tg_territoire | Niveau et territoire de rattachement : commune, préfecture, ministère, national | Agents publics ; champ propre |

Le champ act est celui que définit la RFC 8693 pour représenter une chaîne de délégation. Les trois champs propres portent le préfixe tg_, pour ne jamais entrer en collision avec un champ normalisé ; leurs valeurs sont à fixer avec la brique Autorisations.

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
