# 6. Exigences fonctionnelles

## 6.1 Collecte et zones

| Id | Exigence | Niveau |
|---|---|---|
| LAC-COL-01 | Aucune source n'entre dans le lac sans fiche au catalogue et accord de son responsable de données. | OBLIGATOIRE |
| LAC-COL-02 | La zone brute n'est accessible qu'aux traitements de préparation, jamais aux utilisateurs. | OBLIGATOIRE |
| LAC-COL-03 | Les identifiants directs sont remplacés à l'entrée de la zone préparée par un pseudonyme propre au lac. | OBLIGATOIRE |
| LAC-COL-04 | La table de correspondance entre pseudonymes et identifiants est tenue à part, sous contrôle de [instance à désigner]. | OBLIGATOIRE |
| LAC-COL-05 | La zone brute est purgée après [durée]. | OBLIGATOIRE |

## 6.2 Produits de données

| Id | Exigence | Niveau |
|---|---|---|
| LAC-PRD-01 | Un produit a un responsable nommé, un contrat publié et une fiche au catalogue. | OBLIGATOIRE |
| LAC-PRD-02 | Le contrat fixe le schéma, la fréquence, les règles de qualité et les usages autorisés. | OBLIGATOIRE |
| LAC-PRD-03 | Les règles de qualité sont contrôlées à chaque mise à jour ; un échec bloque la publication. | OBLIGATOIRE |
| LAC-PRD-04 | Un changement de schéma qui casse les usages suit le préavis du socle (SOC-STD-05). | OBLIGATOIRE |
| LAC-PRD-05 | Le lignage du produit est produit automatiquement et publié au catalogue. | RECOMMANDÉ |
| LAC-PRD-06 | Un produit sans utilisateur depuis [12] mois est réexaminé. | RECOMMANDÉ |

## 6.3 Accès et usage

| Id | Exigence | Niveau |
|---|---|---|
| LAC-ACC-01 | L'accès à un produit découle de sa classification et des accès accordés au catalogue. | OBLIGATOIRE |
| LAC-ACC-02 | Les droits s'appliquent à la ligne et à la colonne. | RECOMMANDÉ |
| LAC-ACC-03 | Toute extraction d'un produit `restreinte` est journalisée et limitée à la finalité accordée. | OBLIGATOIRE |
| LAC-ACC-04 | La réidentification d'une personne est interdite, sauf procédure prévue par la loi. | OBLIGATOIRE |
| LAC-ACC-05 | Un résultat sorti de l'espace de travail respecte le seuil de secret statistique. | OBLIGATOIRE |

## 6.4 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| LAC-AGT-01 | Un agent ne lit que des produits, jamais les zones brute ou préparée. | OBLIGATOIRE |
| LAC-AGT-02 | Un agent lit un produit par un serveur MCP, en lecture seule, dans la limite de l'usage par l'IA inscrit au catalogue. | OBLIGATOIRE |
| LAC-AGT-03 | Une base de connaissance est un produit : elle a un responsable, une date de validité et une source pour chaque passage. | OBLIGATOIRE |
| LAC-AGT-04 | Un produit ne sert à l'entraînement ou à l'ajustement d'un modèle que si son contrat le prévoit. | OBLIGATOIRE |
| LAC-AGT-05 | Les requêtes écrites par un agent sont plafonnées en volume et en durée. | OBLIGATOIRE |

## 6.5 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| LAC-CTR-01 | Une source sur liaison instable alimente le lac par lots différés, avec reprise et contrôle d'empreinte. | OBLIGATOIRE |
| LAC-CTR-02 | Un produit peut être publié en extrait allégé pour un usage local hors ligne, s'il est classé `ouverte` ou `interne`. | OPTIONNEL |
| LAC-CTR-03 | Une collecte de terrain hors ligne (enquête, recensement) est horodatée sur le terminal et versée au retour de la connexion. | RECOMMANDÉ |
