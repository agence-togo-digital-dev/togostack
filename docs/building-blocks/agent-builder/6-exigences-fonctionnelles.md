# 6. Exigences fonctionnelles

## 6.1 Conception et enregistrement

| Id | Exigence | Niveau |
|---|---|---|
| CAG-CON-01 | Tout agent a une fiche : administration responsable, mission, public, outils, connaissances, limites, superviseur. | OBLIGATOIRE |
| CAG-CON-02 | Tout agent est enregistré auprès de TogoConnect et porte un certificat avant sa mise en service. | OBLIGATOIRE |
| CAG-CON-03 | Un agent ne reçoit que les outils nécessaires à sa mission. | OBLIGATOIRE |
| CAG-CON-04 | Une fiche d'agent est versionnée ; toute modification repasse l'évaluation. | OBLIGATOIRE |
| CAG-CON-05 | L'agent est classé selon son risque : `information`, `assistance`, `action`. | OBLIGATOIRE |

## 6.2 Serveurs MCP et outils

| Id | Exigence | Niveau |
|---|---|---|
| CAG-MCP-01 | Chaque brique publie un serveur MCP, tenu par le responsable de la brique. | RECOMMANDÉ |
| CAG-MCP-02 | Chaque outil déclare ce qu'il fait, ses entrées, ses effets et son niveau : `lecture`, `ecriture`, `acte_a_fort_enjeu`. | OBLIGATOIRE |
| CAG-MCP-03 | Un serveur MCP vérifie à chaque appel le certificat de l'agent et le jeton délégué de l'usager. | OBLIGATOIRE |
| CAG-MCP-04 | Un outil de niveau `acte_a_fort_enjeu` exige une confirmation humaine, recueillie hors de la conversation avec l'agent. | OBLIGATOIRE |
| CAG-MCP-05 | Un serveur MCP n'expose rien de plus que l'API de sa brique. | OBLIGATOIRE |
| CAG-MCP-06 | Un texte lu par un outil (pièce, message, page) est traité comme une donnée, jamais comme une instruction. | OBLIGATOIRE |

## 6.3 Connaissances et réponses

| Id | Exigence | Niveau |
|---|---|---|
| CAG-CNS-01 | Une base de connaissance est validée par l'administration responsable et porte une date de validité. | OBLIGATOIRE |
| CAG-CNS-02 | Une réponse sur une règle ou une procédure cite sa source. | OBLIGATOIRE |
| CAG-CNS-03 | Faute de source, l'agent dit qu'il ne sait pas et oriente vers une personne. | OBLIGATOIRE |
| CAG-CNS-04 | L'agent ne donne pas d'avis juridique ou médical individuel. | OBLIGATOIRE |

## 6.4 Évaluation

| Id | Exigence | Niveau |
|---|---|---|
| CAG-EVA-01 | Aucun agent n'entre en service sans avoir passé un jeu d'essais approuvé par l'administration responsable. | OBLIGATOIRE |
| CAG-EVA-02 | L'évaluation couvre l'exactitude, le refus des demandes hors mission, la résistance aux manipulations et l'équité entre publics. | OBLIGATOIRE |
| CAG-EVA-03 | Chaque langue est évaluée à part, avec des locuteurs ; elle n'est ouverte que si elle atteint le seuil fixé. | OBLIGATOIRE |
| CAG-EVA-04 | L'évaluation est rejouée à chaque changement de modèle, d'outil ou de connaissance. | OBLIGATOIRE |

## 6.5 Exploitation et supervision

| Id | Exigence | Niveau |
|---|---|---|
| CAG-SUP-01 | L'usager est informé qu'il échange avec un agent automatique. | OBLIGATOIRE |
| CAG-SUP-02 | L'usager peut à tout moment demander une personne ; la conversation lui est transmise. | OBLIGATOIRE |
| CAG-SUP-03 | Un agent ne prend aucune décision défavorable à l'usager. | OBLIGATOIRE |
| CAG-SUP-04 | Chaque échange est tracé : demande, outils appelés, sources, réponse, versions de l'agent et du modèle. | OBLIGATOIRE |
| CAG-SUP-05 | Le superviseur peut suspendre un agent sans délai. | OBLIGATOIRE |
| CAG-SUP-06 | Un échantillon d'échanges est relu chaque [mois] ; les erreurs alimentent le jeu d'essais. | RECOMMANDÉ |
| CAG-SUP-07 | Le contenu des conversations est effacé après [durée] ; les traces rattachées à un dossier suivent le sort du dossier. | OBLIGATOIRE |

## 6.6 Passerelle de modèles

| Id | Exigence | Niveau |
|---|---|---|
| CAG-MOD-01 | Tout appel à un modèle passe par la passerelle. | OBLIGATOIRE |
| CAG-MOD-02 | La passerelle tient la liste des modèles admis, par niveau de classification des données. | OBLIGATOIRE |
| CAG-MOD-03 | La passerelle masque les identifiants directs avant tout envoi à un modèle hébergé hors du territoire. | OBLIGATOIRE |
| CAG-MOD-04 | Le remplacement d'un modèle se fait sans modification des fiches d'agents. | RECOMMANDÉ |

## 6.7 Usage par les agents IA

La brique est celle qui produit les agents. Deux règles propres s'ajoutent.

| Id | Exigence | Niveau |
|---|---|---|
| CAG-AGT-01 | Un agent qui en appelle un autre lui transmet au plus ses propres droits, et le jeton délégué garde la trace de la chaîne. | OBLIGATOIRE |
| CAG-AGT-02 | Un agent ne crée ni ne modifie un agent ou un outil en service. | OBLIGATOIRE |

## 6.8 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| CAG-CTR-01 | Un agent d'information est accessible par SMS, USSD ou voix, sans données mobiles. | RECOMMANDÉ |
| CAG-CTR-02 | Les réponses sont courtes par défaut et tiennent dans les limites du canal. | OBLIGATOIRE |
| CAG-CTR-03 | Un guichet hors ligne peut embarquer un petit modèle et une base de connaissance locale, pour l'information seulement. | OPTIONNEL |
| CAG-CTR-04 | Un agent hors ligne n'exécute aucun outil d'écriture ; il prépare l'action, exécutée au retour de la connexion après confirmation. | OBLIGATOIRE |
