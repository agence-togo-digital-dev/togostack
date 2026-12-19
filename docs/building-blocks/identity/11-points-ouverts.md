# 11. Points ouverts

## 11.1 Décisions arrêtées

Toutes les décisions ci-dessous ont été rendues le 19 décembre 2026.

| Sujet | Décision |
|---|---|
| Fédération | TogoConnect, opéré par l'ATD, est intégré à la brique comme fédération d'identité. |
| Identité fondationnelle | L'ANID est le fournisseur d'identité fondationnel ; d'autres fournisseurs peuvent être ajoutés. |
| Sécurité des échanges | Les échanges de serveur à serveur sont sécurisés par mTLS. |
| Raccordement de l'ANID | Fournisseur d'identité (eSignet, Keycloak ou autre) pour authentifier l'usager ; RSIA pour les vérifications sans usager présent. |
| Référentiel des niveaux de garantie | Fixé par le régulateur de la digitalisation de l'État, avec l'ANCy pour le volet sécurité. |
| Identifiant transmis aux services | Identifiant dérivé par secteur ; NIU sous convention uniquement. |
| Périmètre de la version 1.0 | Mandat et mode assisté, délégation aux agents IA, vérification hors ligne, fournisseur externe pour les personnes sans NIU. |
| Modèle de fiche | La brique Identité sert de référence pour valider le modèle de fiche de la TOGOSTACK. |
| Socle commun | Les exigences communes à toutes les briques sont sorties des fiches et regroupées dans un socle commun. |
| Sections obligatoires | Chaque fiche comporte une section « usage par les agents IA » et une section « mode contraint ». |
| Nommage | Nom du standard quand il existe, français sinon, préfixe `tg_` pour les champs ajoutés à une structure standard. |

## 11.2 Points à vérifier sur l'existant

Ces points conditionnent le passage à la version 1.0. Aucun ne remet en cause l'architecture ; ils peuvent modifier le chapitre 8 et certaines exigences.

| Point | Auprès de | Chapitres concernés |
|---|---|---|
| Protocole, points d'accès et attributs actuellement exposés par TogoConnect | ATD | 7, 8 |
| Services déjà raccordés à TogoConnect et fournisseurs d'identité déjà branchés | ATD | 6, 10 |
| Autorité émettrice des certificats mTLS actuels de TogoConnect | ATD, CDA | 5 |
| Disponibilité d'eSignet dans la version de MOSIP déployée | ANID | 6 |
| Signature du QR code de la carte e-ID et possibilité de vérification hors ligne | ANID | 6, 9 |
| Fiabilité du lien entre numéro de téléphone et NIU | ANID, opérateurs | 4, 9 |
| Base légale de l'authentification par SMS et USSD | ANID, IPDCP | 4, 6 |
| Régime juridique du mandat numérique | Ministère de la Justice | 6, 7 |
| Autorité qui opère le fournisseur d'identité externe | ANID, service des visas | 6 |
| Identifiant dérivé recalculé à chaque connexion ou conservé par TogoConnect | ATD, IPDCP | 7 |
| Adresses de publication des schémas et de l'interface des mandats | ATD | 7, 8 |

## 11.3 Valeurs à fixer

| Valeur | Par |
|---|---|
| Nomenclature des secteurs et rattachement de chaque service | ATD, après avis de l'IPDCP |
| Critères détaillés de chaque niveau de garantie | Régulateur, ANCy |
| Valeurs des niveaux de garantie dans les jetons (`acr`) | ATD |
| Disponibilité cible de TogoConnect et des fournisseurs d'identité | ATD, fournisseurs |
| Durée de conservation des journaux | IPDCP |
| Niveau maximal d'une vérification hors ligne | Régulateur, ANCy |
| Langues nationales des écrans | ATD |
| Date de fin de la période de transition | [instance à désigner] |
