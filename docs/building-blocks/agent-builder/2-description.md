# 2. Description

## 2.1 Objet

Concevoir un agent, lui attribuer des outils et des connaissances, l'évaluer, l'exploiter, le superviser et le retirer.

## 2.2 Différence avec la brique GovStack correspondante

GovStack ne comporte pas de brique équivalente. C'est par cette brique que la TOGOSTACK vise un gouvernement natif IA, au-delà de la digitalisation.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Administration responsable** | Décide de créer un agent, en répond, valide ses connaissances |
| **Concepteur** | Agent public ou prestataire qui configure l'agent |
| **Opérateur** | Exploite l'atelier, la passerelle de modèles, le registre des outils |
| **Responsable d'une brique** | Publie le serveur MCP de sa brique |
| **Superviseur** | Personne qui suit l'agent en service et reprend la main |
| **Usager, agent public** | Personne que l'agent assiste |

## 2.4 Vue d'ensemble

```
 Canaux : web · messagerie · voix · USSD · guichet
                    │
                 AGENT  ◄── fiche d'agent : mission, outils, connaissances, limites
                    │
     ┌──────────────┼──────────────────────────┐
     ▼              ▼                          ▼
 Passerelle     Serveurs MCP               Bases de connaissance
 de modèles     DEM · REG · PAI · NOT      (produits de données, LAC)
                SIG · ARC · CAT · DEC
     │              │
     │              └─► jeton délégué (IDN) ─► briques
     └─► modèles admis selon la classification des données
                    │
          Journal, évaluation, supervision humaine
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Identité** | Certificats, jetons délégués | L'enregistrement des agents |
| **Toutes les briques** | Leurs serveurs MCP | Les règles d'écriture d'un serveur MCP |
| **Lac et produits** | Les bases de connaissance | Rien |
| **Catalogue** | L'usage par l'IA autorisé pour chaque jeu | Rien |
| **Notification** | Les canaux de conversation | Rien |
| **Archivage** | La conservation des traces | Les traces à verser |

## 2.6 Hors périmètre

* Entraînement de modèles de fondation.
* Outils d'IA de bureautique des agents publics, sans lien avec les briques.
* Décision administrative, qui reste humaine.
