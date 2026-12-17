# 6. Interfaces de service — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

## 8.1 Accès aux services

Le contrat métier du fournisseur reste le contrat de référence. Le préfixe logique GovStack est repris pour le profil compatible :

/r1/{instanceId}/{memberClass}/{member}/{application}/{service}/{path}

Exemple fictif, sans données réelles :

GET /r1/TG/GOV/administration-b/registre/references/v1/records/DEMO-001 HTTP/1.1    
    Host: echange-consommateur.example

L'identifiant technique du consommateur est établi selon le profil de transport ; aucun simple en-tête fourni par le client ne constitue à lui seul une preuve d'identité. Les valeurs TG et GOV sont illustratives, à confirmer dans la nomenclature nationale. L'URL réelle, les en-têtes et les modalités de certificat sont définis dans le profil d'intégration. Le chemin métier et sa version proviennent du contrat publié.

## 8.2 Découverte

| Opération de référence GovStack | Finalité | Exigences |
|---|---|---|
| GET /r1/listClients | Membres et applications visibles | FR-20 |
| GET /r1/{instanceId}/{memberClass}/{member}/{application}/listMethods | Services/opérations publiés | FR-20 |
| GET /r1/{instanceId}/{memberClass}/{member}/{application}/allowedMethods | Services/opérations autorisés | FR-21 |
| Récupération de la description OpenAPI du service (contrat GovStack §8.2) | Description exploitable par un intégrateur | FR-22 |

Les chemins sont des références de compatibilité et non l'inventaire des interfaces nationales actuellement déployées. Le contrat officiel GovStack Directory Services API doit être importé, versionné et testé ; les différences éventuelles entre préfixes décrits dans le texte et dans le YAML doivent être résolues explicitement dans le profil d'intégration.

## 8.3 Interfaces d'administration et de supervision

L'inscription, l'approbation et la révocation peuvent être réalisées par une interface administrative ou une API protégée. Le profil national doit publier le contrat des interfaces effectivement exposées ; il n'impose pas de nouvel endpoint d'administration arbitraire. Les métriques doivent être consultables via une interface sécurisée.

## 8.4 Événements

Pour le profil événementiel, reprendre le contrat Pub/Sub GovStack référencé en §8 de la spécification amont : déclaration de types, publication, gestion des abonnements et distribution. Les choix de schémas, durées de vie, réessais et traitement des échecs doivent être documentés. Aucun événement ne doit exposer davantage de données que nécessaire.

## 8.5 Erreurs et compatibilité

Les codes suivants sont une convention cible proposée pour les erreurs HTTP générées par le médiateur : 400 (requête invalide), 401 (authentification absente ou invalide), 403 (accès refusé), 404 (ressource non visible ou inexistante), 502 (échec amont), 503 (indisponibilité), 504 (délai dépassé). Le profil précisera la correspondance avec les erreurs natives et le traitement des réponses du fournisseur. Le corps d'erreur ne révèle pas de secret ni de détail interne. Les consommateurs conservent l'identifiant de corrélation.

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
