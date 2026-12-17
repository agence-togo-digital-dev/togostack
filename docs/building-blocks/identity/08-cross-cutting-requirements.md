# 8. Exigences transversales spécifiques — Identité et délégation

> **Identifiant :** `togostack-bb-identite` · **Version source :** `v0.1` (`0.1.0`) · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Les exigences suivantes durcissent le socle pour cette brique ; aucune ne le remplace.

| Réf. | Niveau | Exigence | Étend | Vérification |
|---|---|---|---|---|
| CFR-01 | Doit | La brique est de classe Critique ; ce classement ne peut pas être abaissé | togostack-cfr#QUA-01 | Revue |
| CFR-02 | Doit | Quand le niveau national est injoignable, une administration en profil Standard ou Confidentiel continue d'authentifier ses agents publics pour ses briques locales | togostack-cfr#QUA-05 | Test |
| CFR-03 | Doit | La durée de vie d'un jeton, d'un jeton délégué et d'une session est plafonnée ; un jeton délégué n'excède jamais celle du jeton de l'usager | togostack-cfr#SEC-02 | Test |
| CFR-04 | Doit | Après un nombre fixé d'échecs d'authentification, le compte est bloqué temporairement et l'événement est journalisé | togostack-cfr#SEC-01 | Test |
| CFR-05 | Doit | Les journaux d'identité sont conservés pendant la durée fixée, puis versés à l'archivage | togostack-cfr#SEC-14 | Audit |
| CFR-06 | Doit | La brique déclare un temps maximal de délivrance d'un jeton, mesuré en continu | togostack-cfr#QUA-11 | Test |
| CFR-07 | Doit | Les données d'identité et les journaux de la brique sont hébergés au Togo | togostack-cfr#DAT-12 | Audit |

Les valeurs de CFR-03 à CFR-06 sont à fixer avec l'ANCy et les exploitants.

---

[Retour à l'accueil de la brique Identité et délégation](README.md)
