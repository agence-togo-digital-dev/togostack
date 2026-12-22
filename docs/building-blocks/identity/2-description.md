# 2. Description

## 2.1 Objet

La brique Identité fournit aux autres briques et aux services de la TOGOSTACK cinq capacités :

* authentifier une personne à un niveau de garantie connu ;
* restituer une identité fiable et identique quel que soit le moyen d'authentification ;
* recueillir et tracer le consentement de la personne ;
* représenter une personne, physique ou morale, par une autre (mandat), ou une personne par un agent logiciel (délégation) ;
* traduire, pour les briques autorisées, l'identifiant d'une personne d'un secteur à l'autre.

## 2.2 Différence avec la brique Identité de GovStack

La brique GovStack couvre aussi l'enrôlement et la gestion du cycle de vie de l'identité. Au Togo, ces fonctions sont déjà assurées par l'ANID dans le cadre de l'e-ID. Elles sont donc **hors périmètre** de la présente brique, qui se limite à l'usage de l'identité par les services.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **ATD** | Opérateur de TogoConnect : fédération, consentement, raccordement des services et des fournisseurs d'identité |
| **ANID** | Fournisseur d'identité fondationnel : crée l'identité (NIU), la prouve via l'e-ID, tient le registre de référence |
| **Fournisseurs d'identité dérivés** | Authentifient une personne dont l'identité a été établie auprès de l'ANID |
| **Fournisseur d'identité externe** | Authentifie les personnes sans NIU (étrangers non-résidents) |
| **Fournisseurs de service** | Administrations et organismes qui consomment l'identité |
| **CDA** | Opérateur de la PKI gouvernementale : certificats des machines |
| **ATD, régulateur de la digitalisation de l'État** | Fixe le référentiel des niveaux de garantie |
| **ANCy** | Valide le volet sécurité du référentiel |
| **IPDCP** | Contrôle la protection des données |

## 2.4 Vue d'ensemble

```
   Usager ──────────────► Service (fournisseur de service)
     │                          │  OpenID Connect + mTLS
     │                          ▼
     │                    TogoConnect (ATD)
     │                          │  OpenID Connect + mTLS
     │          ┌───────────────┼────────────────┐
     ▼          ▼               ▼                ▼
 s'authentifie  ANID        FI dérivés       FI externe
 auprès du FI   (fondationnel)               (sans NIU)
 de son choix       ▲
                    │  RSIA (serveur à serveur)
                    └── vérification, rattachement au NIU
```

L'ANID se raccorde par les deux circuits ci-dessous, qui coexistent et ne se confondent pas.

| Circuit | Usage | Support |
|---|---|---|
| **Authentification** | Une personne est présente et se connecte | OpenID Connect, via TogoConnect |
| **Vérification** | Aucun usager présent : contrôle d'un dossier, rattachement d'un fournisseur dérivé au NIU, e-KYC | RSIA, services `verify` et `getAttributes` de l'ANID |

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Échange de données (RSIA)** | Le transport des vérifications auprès de l'ANID (`verify`, `getAttributes`) et du registre des entreprises | L'identifiant dérivé qui désigne une personne dans les échanges |
| **PKI gouvernementale** | Les certificats des services, des fournisseurs d'identité et des agents | Rien |
| **Registres et référentiels** | La nomenclature des secteurs, les codes des administrations et des lieux, la qualité de représentant légal d'une personne morale | L'identifiant dérivé, la correspondance entre secteurs |
| **Notification et messagerie** | L'envoi des avertissements de sécurité à l'usager (IDN-FRA-02) | L'identifiant dérivé, la correspondance entre secteurs |
| **Paiement** | Rien | L'identifiant dérivé, la correspondance entre secteurs |
| **Signature électronique** | Rien | L'identité authentifiée du signataire et son niveau de garantie |
| **Concepteur d'agents et de MCP** | Rien | L'enregistrement des agents, leurs jetons délégués et leurs jetons propres |
| **Toutes les autres briques** | Rien | L'authentification des usagers et l'identité pivot |

## 2.6 Hors périmètre

* Enrôlement biométrique, attribution du NIU, émission de la carte e-ID (ANID).
* Signature électronique (brique dédiée, adossée à la PKI).
* Immatriculation des personnes morales (registre des entreprises, brique Registres et référentiels).
* Gestion des habilitations métier dans chaque service : la brique dit *qui* est la personne, pas *ce qu'elle a le droit de faire* dans une application.
