# 8. API de service

## 8.1 Interfaces offertes

| Interface | Rôle |
|---|---|
| Model Context Protocol | Découverte et appel des outils ; standard cité, non redécrit |
| `/agents` (GET, POST) | Créer et lister les fiches d'agents |
| `/agents/{id}/evaluations` (POST, GET) | Lancer et lire une évaluation |
| `/agents/{id}/statut` (PUT) | Mettre en service, suspendre, retirer |
| `/outils` (GET) | Registre des outils |
| `/echanges/{id}` (GET) | Lire une trace, pour le superviseur |
| Passerelle de modèles | Interface unique vers les modèles [format à retenir au dossier d'architecture] |

## 8.2 Interfaces exigées

De la brique Identité : enregistrement de l'agent, échange de jetons (RFC 8693). De chaque brique : un serveur MCP conforme à 6.2.

## 8.3 Codes d'erreur

`tg_outil_non_attribue`, `tg_confirmation_requise`, `tg_modele_non_admis`, `tg_agent_suspendu`.
