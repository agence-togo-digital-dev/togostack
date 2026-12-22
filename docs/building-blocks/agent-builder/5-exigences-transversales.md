# 5. Exigences transversales

## 5.1 Exigences du socle commun applicables

| Domaine du socle | Applicable | Précision |
|---|---|---|
| Tous les domaines | Oui | |
| Usage par les agents IA (SOC-IA) | Oui | La brique fournit les moyens de satisfaire SOC-IA-01 à SOC-IA-04 dans toutes les autres |
| Inclusion (SOC-INC) | Oui | La voix et les langues nationales passent en grande partie par les agents |

## 5.2 Exigences propres à la brique

| Id | Exigence | Niveau |
|---|---|---|
| CAG-EXT-01 | Les serveurs MCP suivent la spécification Model Context Protocol et son cadre d'autorisation OAuth. | OBLIGATOIRE |
| CAG-EXT-02 | Les données `restreinte` ou `sensible` ne sont traitées que par un modèle hébergé sur le territoire national ou dans un environnement approuvé par l'ANCy et l'IPDCP. | OBLIGATOIRE |
| CAG-EXT-03 | Aucune donnée d'usager ne sert à l'entraînement d'un modèle par un fournisseur tiers. | OBLIGATOIRE |
| CAG-EXT-04 | Fiches d'agents, outils et jeux d'essais sont exportables dans un format ouvert ; le code produit pour l'État est déposé sur ses dépôts, sous licence libre. | OBLIGATOIRE |
| CAG-EXT-05 | Chaque agent déclare sa disponibilité cible ; l'indisponibilité de l'agent ne bloque jamais la démarche, qui reste possible par les autres canaux. | OBLIGATOIRE |
| CAG-EXT-06 | Le coût d'usage des modèles est mesuré par agent et plafonné. | RECOMMANDÉ |
