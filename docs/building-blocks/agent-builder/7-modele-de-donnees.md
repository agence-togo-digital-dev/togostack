# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    ADMINISTRATION ||--o{ AGENT : "repond de"
    AGENT ||--|{ VERSION_DE_FICHE : "decrit par"
    AGENT }o--o{ OUTIL : utilise
    SERVEUR_MCP ||--|{ OUTIL : expose
    BRIQUE ||--o| SERVEUR_MCP : publie
    AGENT }o--o{ BASE_DE_CONNAISSANCE : consulte
    AGENT ||--o{ EVALUATION : subit
    AGENT ||--o{ ECHANGE : conduit
    ECHANGE ||--o{ APPEL_D_OUTIL : comporte
    MODELE ||--o{ ECHANGE : sert
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Fiche d'agent, évaluation | Administration responsable | Oui |
| Enregistrement et certificat de l'agent | TogoConnect, CDA | Référence |
| Serveur MCP, outil | Responsable de la brique | Description au registre des outils |
| Base de connaissance | Administration responsable | Non : produit de données du lac |
| Échange, appel d'outil | Administration responsable | Oui, durée limitée, puis archivage selon le dossier |
| Modèle | Fournisseur du modèle | Liste des modèles admis |

## 7.3 Objets

**Fiche d'agent** (complète l'objet `agent` de la brique Identité)

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_agent` | chaîne | toujours | Identifiant, celui de TogoConnect |
| `responsable` | chaîne | toujours | Administration |
| `mission` | chaîne | toujours | Ce que l'agent fait, et ne fait pas |
| `classe_risque` | chaîne | toujours | `information`, `assistance`, `action` |
| `outils` | liste | toujours | Outils attribués |
| `connaissances` | liste | toujours | Bases de connaissance |
| `langues`, `canaux` | liste | toujours | Langues et canaux ouverts |
| `superviseur` | chaîne | toujours | Fonction désignée |
| `version`, `statut` | chaîne | toujours | `test`, `production`, `suspendu`, `retire` |

**Outil** : `id_outil`, `serveur`, `description`, `entrees`, `effets`, `niveau` (`lecture`, `ecriture`, `acte_a_fort_enjeu`).

**Trace d'échange** : `id_echange`, `id_agent`, `version_agent`, `modele`, `sub`, `canal`, `appels` (outil, résultat), `sources`, `reprise_en_main`, `horodatage`.
