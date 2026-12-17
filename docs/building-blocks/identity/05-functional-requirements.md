# 5. Exigences fonctionnelles — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Ils décrivent le comportement attendu ; les douze premières portent sur l'authentification des quatre populations.

| Réf. | Niveau | Exigence | Fonction | Vérification |
|---|---|---|---|---|
| FR-01 | Doit | La brique authentifie un agent public à partir de l'annuaire de son administration, sans recréer son compte | KF1 | Test |
| FR-02 | Doit | Un second facteur est exigé pour accéder à des données classées sensibles et à toute fonction d'administration, ainsi que pour tout accès depuis l'extérieur du réseau de l'administration | KF1 | Test |
| FR-03 | Doit | Les agents d'une administration sans annuaire, par exemple une commune, ont un compte dans l'annuaire national hébergé | KF1 | Test |
| FR-04 | Devrait | L'authentification sans mot de passe, par clé de sécurité, est proposée aux agents publics | KF1 | Revue |
| FR-05 | Doit | Un citoyen s'authentifie par l'e-ID ; la brique ne lui crée ni identifiant ni mot de passe | KF2 | Test |
| FR-06 | Doit | La brique ne transmet à une brique appelante que les attributs du citoyen nécessaires à la démarche | KF2 | Test |
| FR-07 | Doit | Chaque jeton indique le niveau de garantie de l'authentification sur l'échelle de la section 3 | KF1, KF2 | Test |
| FR-08 | Doit | Le jeton d'un utilisateur d'une organisation tierce porte l'identifiant de cette organisation | KF3 | Test |
| FR-09 | Doit | Le système d'une organisation tierce s'authentifie par son certificat client | KF3 | Test |
| FR-10 | Doit | Chaque brique et chaque application a une identité propre ; aucun secret n'est partagé entre deux systèmes | KF4 | Audit |
| FR-11 | Doit | Chaque agent IA inscrit au registre a une identité propre, distincte de celle de son propriétaire | KF4 | Test |
| FR-12 | Doit | Les secrets des systèmes et des agents sont renouvelés à intervalle fixé | KF4 | Audit |

Les exigences suivantes portent sur la délégation, la fédération, le cycle de vie et la preuve. FR-13 à FR-17 et FR-19 sont intangibles : elles traduisent les règles R6 et R7 du cadre.

| Réf. | Niveau | Exigence | Fonction | Vérification |
|---|---|---|---|---|
| FR-13 | Doit | Sur présentation du jeton d'un usager, la brique délivre à un agent IA inscrit au registre un jeton délégué | KF5 | Test |
| FR-14 | Doit | Le jeton délégué nomme deux identités distinctes : l'usager et l'agent IA qui agit | KF5 | Test |
| FR-15 | Doit | Les droits du jeton délégué sont au plus l'intersection des droits de l'usager et du périmètre déclaré de l'agent au registre | KF5 | Test |
| FR-16 | Doit | Le jeton délégué n'est valable que pour une brique destinataire nommée et pour une durée courte, fixée par la section 8 | KF5 | Test |
| FR-17 | Doit | Quand un agent lance un sous-agent, le jeton du sous-agent conserve toute la chaîne de délégation et ne peut pas élargir les droits | KF5 | Test |
| FR-18 | Devrait | L'usager peut consulter les délégations en cours en son nom et les retirer | KF5 | Test |
| FR-19 | Doit | Un agent IA qui travaille sans usager, par exemple une tâche planifiée, agit sous sa propre identité et jamais sous celle d'une personne | KF5 | Test |
| FR-20 | Doit | Un usager authentifié accède à toutes les briques sans s'authentifier de nouveau | KF6 | Test |
| FR-21 | Doit | La déconnexion de l'usager met fin à ses sessions dans toutes les briques et invalide ses délégations | KF6 | Test |
| FR-22 | Doit | Une administration en profil Standard ou Confidentiel peut garder son propre fournisseur d'identité, fédéré avec le niveau national | KF6 | Test |
| FR-23 | Doit | Le départ ou la mutation d'un agent public dans l'annuaire source retire ses accès dans le délai fixé | KF7 | Test |
| FR-24 | Doit | Les comptes à privilèges sont recensés et revus à intervalle fixé | KF7 | Audit |
| FR-25 | Doit | Chaque authentification, chaque délivrance de jeton et chaque délégation sont journalisées : usager, acteur, destinataire, heure, résultat | KF8 | Test |
| FR-26 | Doit | Les clés de signature des jetons sont publiées et renouvelées ; une brique vérifie un jeton sans appeler le niveau central | KF8 | Test |
| FR-27 | Doit | Dès le retrait de l'habilitation d'un tiers, aucun jeton ne lui est plus délivré ; ses jetons en cours sont refusés dès la vérification suivante par introspection, et au plus tard à leur échéance | KF3 | Test |
| FR-28 | Doit | Une tâche longue confiée à un agent IA repose sur une délégation explicite, indépendante de la session, bornée dans le temps et visible dans les délégations en cours | KF5 | Test |
| FR-29 | Devrait | Un jeton délégué est lié à son détenteur, par preuve de possession (DPoP, RFC 9449) ou par certificat client (RFC 8705) | KF5 | Test |
| FR-30 | Doit | Au guichet, un agent public peut agir pour un usager présent ; l'action est faite sous l'identité de l'agent public, et l'accord de l'usager est tracé | KF1 | Test |

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
