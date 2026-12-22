# 2. Description

## 2.1 Objet

Définir des indicateurs, les calculer, les présenter, les diffuser et alerter quand un seuil est franchi.

## 2.2 Différence avec la brique GovStack correspondante

GovStack ne comporte pas de brique équivalente.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Responsable d'indicateur** | Fixe la définition et en répond |
| **Concepteur de tableau de bord** | Compose un tableau à partir des indicateurs |
| **Lecteur** | Décideur, agent, citoyen |
| **INSEED** | Garant des méthodes pour la statistique officielle |
| **Opérateur** | Exploite l'outil |

## 2.4 Vue d'ensemble

```
 Produits de données (LAC) ──► référentiel d'indicateurs ──► tableaux de bord
                               (définition, calcul,          alertes · exports
                                dimensions, seuils)          questions en langage naturel
                                                             portail public
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Lac et produits** | Les produits de données | Les besoins de nouveaux produits |
| **Catalogue** | Le glossaire, la classification | La fiche de chaque indicateur |
| **Registres** | Le référentiel territorial | Rien |
| **Identité** | L'authentification des lecteurs | Rien |
| **Notification** | L'envoi des alertes | Rien |

## 2.6 Hors périmètre

* Préparation des données (brique Lac).
* Production de la statistique officielle (INSEED), que la brique diffuse sans la refaire.
* Suivi d'un dossier individuel (brique Démarches).
