# 6. Exigences fonctionnelles

## 6.1 Fédération (TogoConnect)

| Id | Exigence | Niveau |
|---|---|---|
| IDN-FED-01 | TogoConnect présente à l'usager les fournisseurs d'identité admis pour le niveau de garantie exigé par le service. | OBLIGATOIRE |
| IDN-FED-02 | TogoConnect restitue la même identité pivot quel que soit le fournisseur utilisé. | OBLIGATOIRE |
| IDN-FED-03 | TogoConnect calcule l'identifiant dérivé remis au service, à partir du NIU et du secteur du service. | OBLIGATOIRE |
| IDN-FED-07 | TogoConnect applique le référentiel des niveaux de garantie fixé par le régulateur, avec l'ANCy pour le volet sécurité. | OBLIGATOIRE |
| IDN-FED-04 | TogoConnect indique dans le jeton le niveau de garantie atteint et le type de fournisseur (fondationnel, dérivé, externe). | OBLIGATOIRE |
| IDN-FED-05 | TogoConnect assure la déconnexion unique. | RECOMMANDÉ |
| IDN-FED-06 | Aucun service de la TOGOSTACK n'authentifie d'usager en dehors de TogoConnect. | OBLIGATOIRE |

## 6.2 Fournisseur d'identité fondationnel (ANID)

| Id | Exigence | Niveau |
|---|---|---|
| IDN-FON-01 | L'ANID expose un fournisseur OpenID Connect conforme au profil de la brique. C'est le seul canal d'authentification de l'usager auprès de l'ANID. | OBLIGATOIRE |
| IDN-FON-02 | L'usager s'authentifie sur une page de l'ANID : ses secrets ne transitent pas par l'ATD. | OBLIGATOIRE |
| IDN-FON-03 | L'ANID propose au moins un moyen par niveau de garantie qu'elle déclare couvrir. | OBLIGATOIRE |
| IDN-FON-04 | L'ANID expose par le RSIA les services `verify` et `getAttributes`, pour les vérifications sans usager présent. | OBLIGATOIRE |
| IDN-FON-05 | L'outil retenu par l'ANID (eSignet, Keycloak ou autre) relève de son choix. | OPTIONNEL |

## 6.3 Fournisseurs d'identité dérivés

| Id | Exigence | Niveau |
|---|---|---|
| IDN-DER-01 | Un fournisseur dérivé ne crée pas d'identité. À l'inscription, il vérifie la personne auprès de l'ANID et rattache son moyen d'authentification au NIU. | OBLIGATOIRE |
| IDN-DER-02 | Le niveau de garantie déclaré ne dépasse pas celui de la vérification initiale auprès de l'ANID. | OBLIGATOIRE |
| IDN-DER-03 | Le fournisseur respecte le même profil OpenID Connect et le même format d'identité pivot que l'ANID. | OBLIGATOIRE |
| IDN-DER-04 | Le fournisseur signale à TogoConnect toute compromission d'un moyen d'authentification. | OBLIGATOIRE |

## 6.4 Fournisseur d'identité externe

| Id | Exigence | Niveau |
|---|---|---|
| IDN-EXN-01 | Les personnes sans NIU s'authentifient auprès d'un fournisseur fondé sur un document de voyage. | OBLIGATOIRE |
| IDN-EXN-02 | Le jeton signale que l'identité n'est pas adossée au registre de l'ANID. | OBLIGATOIRE |
| IDN-EXN-03 | Si la personne obtient ensuite un NIU, son identité externe peut y être rattachée. | RECOMMANDÉ |

## 6.5 Fournisseurs de service

| Id | Exigence | Niveau |
|---|---|---|
| IDN-SRV-01 | Le service déclare, lors de son raccordement, sa finalité, les attributs demandés et le niveau de garantie exigé. | OBLIGATOIRE |
| IDN-SRV-02 | Le service ne tient pas de base de comptes ou de mots de passe pour les usagers. | OBLIGATOIRE |
| IDN-SRV-03 | Le service utilise l'identifiant dérivé comme clé de ses dossiers, et non le NIU, sauf base légale. | OBLIGATOIRE |
| IDN-SRV-04 | Le service vérifie le niveau de garantie reçu avant d'ouvrir l'accès. | OBLIGATOIRE |

## 6.6 Période de transition

| Id | Exigence | Niveau |
|---|---|---|
| IDN-TRA-01 | Tant que la couverture de l'e-ID n'est pas complète, une identité de repli (carte nationale d'identité, passeport) est acceptée au niveau faible. | RECOMMANDÉ |
| IDN-TRA-02 | Une identité de repli est rattachée au NIU dès que la personne en obtient un, sans perte de ses dossiers. | OBLIGATOIRE |
| IDN-TRA-03 | La date de fin de la période de transition est fixée par [instance à désigner]. | OBLIGATOIRE |

## 6.7 Mandat et mode assisté

| Id | Exigence | Niveau |
|---|---|---|
| IDN-MAN-01 | Un mandat précise le mandant, le mandataire, l'objet, la durée et le mode d'établissement. | OBLIGATOIRE |
| IDN-MAN-02 | Le lien parent-enfant enregistré par l'ANID vaut mandat pour les démarches concernant l'enfant. | RECOMMANDÉ |
| IDN-MAN-03 | Un agent de guichet agit sous sa propre identité professionnelle, avec l'accord de l'usager, recueilli et tracé. | OBLIGATOIRE |
| IDN-MAN-04 | Le mandant peut révoquer un mandat à tout moment. | OBLIGATOIRE |
| IDN-MAN-05 | Le jeton remis au service distingue la personne concernée et celle qui agit. | OBLIGATOIRE |

## 6.8 Usage par les agents IA

Section obligatoire du modèle de fiche. La brique Identité donne aux agents IA et aux serveurs MCP une identité propre, et leur délivre les jetons avec lesquels ils agissent pour un usager dans les autres briques.

| Id | Exigence | Niveau |
|---|---|---|
| IDN-AGT-01 | Chaque agent et chaque serveur MCP est enregistré auprès de TogoConnect et porte un certificat de la PKI gouvernementale. | OBLIGATOIRE |
| IDN-AGT-02 | Un agent n'agit pour un usager qu'avec un jeton délégué, limité à une démarche et à une durée. | OBLIGATOIRE |
| IDN-AGT-03 | Un agent ne peut pas dépasser le niveau de garantie de la session de l'usager. | OBLIGATOIRE |
| IDN-AGT-04 | Les actes au niveau élevé exigent une confirmation de l'usager. | OBLIGATOIRE |

## 6.9 Mode contraint

Section obligatoire du modèle de fiche. En faible débit, l'authentification par USSD ou SMS (IDN-EXT-40) reste disponible. Hors ligne, la brique permet de vérifier une identité à partir de la carte e-ID.

| Id | Exigence | Niveau |
|---|---|---|
| IDN-HLG-01 | Un terminal habilité vérifie localement le QR code de la carte e-ID. | RECOMMANDÉ |
| IDN-HLG-02 | Les vérifications hors ligne sont journalisées localement et synchronisées dès le retour de la connexion. | OBLIGATOIRE |
| IDN-HLG-03 | Une vérification hors ligne ne dépasse pas le niveau [substantiel]. | OBLIGATOIRE |
