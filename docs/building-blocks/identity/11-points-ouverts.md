# 11. Points ouverts

## 11.1 Décisions arrêtées

| Sujet | Décision | Date |
|---|---|---|
| Fédération | TogoConnect, opéré par l'ATD, est intégré à la brique comme fédération d'identité. | 19 décembre 2026 |
| Identité fondationnelle | L'ANID est le fournisseur d'identité fondationnel ; d'autres fournisseurs peuvent être ajoutés. | 19 décembre 2026 |
| Sécurité des échanges | Les échanges de serveur à serveur sont sécurisés par mTLS. | 19 décembre 2026 |
| Raccordement de l'ANID | Fournisseur d'identité (eSignet, Keycloak ou autre) pour authentifier l'usager ; RSIA pour les vérifications sans usager présent. | 19 décembre 2026 |
| Référentiel des niveaux de garantie | Fixé par le régulateur de la digitalisation de l'État, avec l'ANCy pour le volet sécurité. | 19 décembre 2026 |
| Identifiant transmis aux services | Identifiant dérivé par secteur ; NIU sous convention uniquement. | 19 décembre 2026 |
| Périmètre de la version 1.0 | Mandat et mode assisté, délégation aux agents IA, vérification hors ligne, fournisseur externe pour les personnes sans NIU. | 19 décembre 2026 |
| Modèle de fiche | La brique Identité sert de référence pour valider le modèle de fiche de la TOGOSTACK. | 19 décembre 2026 |
| Socle commun | Les exigences communes à toutes les briques sont sorties des fiches et regroupées dans un socle commun. | 19 décembre 2026 |
| Sections obligatoires | Chaque fiche comporte une section « usage par les agents IA » et une section « mode contraint ». | 19 décembre 2026 |
| Nommage | Nom du standard quand il existe, français sinon, préfixe `tg_` pour les champs ajoutés à une structure standard. | 19 décembre 2026 |
| Bonnes pratiques | La brique intègre les bonnes pratiques de sécurité de l'authentification, dont l'authentification à deux facteurs. | 19 décembre 2026 |
| Régulateur | L'ATD est le régulateur de la TOGOSTACK. | 14 décembre 2026 |
| Correspondance entre secteurs | TogoConnect traduit un identifiant d'un secteur à l'autre, pour les seules briques autorisées, avec une trace de chaque demande. | 22 décembre 2026 |
| Agents IA sans usager | L'agent IA agit sous sa propre identité, avec des droits limités à sa tâche et une administration responsable. | 22 décembre 2026 |

## 11.2 Constats tirés de la documentation de TogoConnect

| Constat | Conséquence dans la fiche |
|---|---|
| TogoConnect repose sur OpenID Connect, flux par code d'autorisation. | Confirme le choix de protocole. |
| Les niveaux de garantie existent déjà : `eidas1`, `eidas2`, `eidas3`. | Ces valeurs sont reprises telles quelles. |
| La procédure d'inscription d'un fournisseur d'identité existe (demande à l'ATD, liste d'éléments à fournir). | Reprise au chapitre 10. |
| L'authentification des machines et la signature des jetons reposent sur un secret partagé. | Écart avec la cible ; trajectoire au chapitre 8.8. |

## 11.3 Propositions des versions 0.4 et 0.5, à valider

Ces exigences n'ont pas encore été arbitrées.

| Sujet | Proposition | À valider par |
|---|---|---|
| Définition des niveaux par les facteurs | Un facteur au niveau faible, deux facteurs de catégories différentes au niveau substantiel, un facteur matériel ou biométrique au niveau élevé | Régulateur, ANCy |
| Code par SMS ou USSD | Admis seul au niveau faible ; admis comme second facteur au niveau substantiel, avec contrôle du changement de carte SIM | Régulateur, ANCy |
| Élévation du niveau en cours de session | Un service peut exiger une authentification plus forte ou plus récente avant un acte sensible | ATD |
| Mots de passe | Règles du chapitre 6.10, dont la longueur selon le nombre de facteurs (NIST SP 800-63B-4) et l'abandon du renouvellement périodique imposé | ANCy |
| Durées de session et de validité des jetons | Valeurs entre crochets des chapitres 5 et 6.11 | ATD, ANCy |
| Récupération d'accès | Jamais plus faible que le niveau du compte ; en présence d'un agent au niveau élevé | ATD, ANID |
| Notification de l'usager | À chaque nouvelle connexion depuis un appareil inconnu et à chaque changement de moyen d'authentification | ATD |
| Trajectoire de mise à niveau de TogoConnect | Trois paliers du chapitre 8.8 | ATD |
| Adresse électronique facultative | Le périmètre `email` cesse d'être obligatoire | ATD |
| Personnes morales | Une personne physique agit pour l'entreprise en vertu d'un mandat ; aucun compte d'entreprise | ATD, teneur du registre des entreprises |
| Fin du secret partagé | Migration de tous les raccordements existants avant une date limite, puis suspension | ATD, ANCy |
| Secteur propre aux briques transversales | Notification et Paiement forment chacune un secteur, pour que leurs données ne se croisent pas | ATD, IPDCP |
| Disponibilité de TogoConnect | [99,9 %] au lieu de [99,5 %], car des briques à [99,9 %] en dépendent | ATD |

## 11.4 Points à vérifier sur l'existant

| Point | Auprès de | Chapitres concernés |
|---|---|---|
| Documentation du volet fournisseur de service de TogoConnect | ATD | 8.1 |
| Présence effective du mTLS, non mentionné dans la documentation | ATD | 5, 8.7 |
| Noms réels des attributs transmis : français ou standard | ATD | 7, 8.7 |
| Écarts du tableau 8.7 : documentation en retard ou état réel du système | ATD | 8 |
| Rôle des fournisseurs de données, cités dans la documentation | ATD | 2 |
| Services déjà raccordés et fournisseurs d'identité déjà branchés | ATD | 6, 10 |
| Disponibilité d'eSignet dans la version de MOSIP déployée | ANID | 6 |
| Signature du QR code de la carte e-ID et possibilité de vérification hors ligne | ANID | 6, 9 |
| Fiabilité du lien entre numéro de téléphone et NIU ; détection du changement de carte SIM | ANID, opérateurs | 4, 6, 9 |
| Base légale de l'authentification par SMS et USSD | ANID, IPDCP | 4, 6 |
| Régime juridique du mandat numérique | Ministère de la Justice | 6, 7 |
| Autorité qui opère le fournisseur d'identité externe | ANID, service des visas | 6 |
| Identifiant dérivé recalculé à chaque connexion ou conservé par TogoConnect. Pour traduire un identifiant, TogoConnect doit pouvoir remonter à la personne : soit par une table protégée, soit par un calcul réversible à clé secrète | ATD, ANCy, IPDCP | 6.13, 7 |
| Teneur du registre des entreprises, identifiant qui fait foi et raccordement au RSIA | CFE, OTR, cellule RSIA | 6.14, 9.12 |
| Raccordements qui utilisent encore un secret partagé | ATD | 6.6, 8.8 |
| Adresses de publication des schémas et des interfaces | ATD | 7, 8 |

## 11.5 Valeurs à fixer

| Valeur | Par |
|---|---|
| Nomenclature des secteurs et rattachement de chaque service | ATD, après avis de l'IPDCP |
| Critères détaillés de chaque niveau de garantie | Régulateur, ANCy |
| Durées de session, de validité des jetons et des codes à usage unique | ATD, ANCy |
| Longueur minimale des mots de passe, seuils de blocage | ANCy |
| Délai de mise en conformité des raccordements existants | ATD |
| Date limite de migration des secrets partagés | ATD, ANCy |
| Plafonds de correspondance entre secteurs, par convention | ATD, après avis de l'IPDCP |
| Durée d'un jeton propre d'agent IA | ATD, ANCy |
| Fréquence de renouvellement des clés de signature | ATD, ANCy |
| Fournisseurs d'identité dérivés et externe admis | ATD |
| Instance qui adopte la fiche | [instance à désigner] |
| Disponibilité cible de TogoConnect et des fournisseurs d'identité | ATD, fournisseurs |
| Durée de conservation des journaux | IPDCP |
| Niveau maximal d'une vérification hors ligne | Régulateur, ANCy |
| Langues nationales des écrans | ATD |
| Date de fin de la période de transition | [instance à désigner] |
