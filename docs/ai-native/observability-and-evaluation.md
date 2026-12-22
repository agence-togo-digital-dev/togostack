# Observabilité, traçabilité et évaluation

`togostack-surete-ia` · `togostack-cfr-ia` · `togostack-resilience` · Version `1.0.0` · État : `Publiée` · Mise à jour : `22/12/2026`

## En bref

Aucun agent IA n'est exploité sans mesure continue de ses appels, de ses coûts, de ses sources et de sa qualité en français et dans les langues nationales. L'observabilité combine les traces au format commun, six indicateurs suivis par la brique Observabilité et sûreté de l'IA, les campagnes d'essais avant mise en service et le banc d'évaluation des modèles.

## Traces au format commun et citation vérifiable

L'ensemble des appels émis par les agents IA et les briques converge vers une supervision unifiée régie par les [Exigences transversales](../architecture/cross-cutting-requirements.md), le [Contrat natif IA](ai-native-contract.md) et la [Résilience, exploitation et support](../architecture/resilience-and-operations.md).

| Volet | Mécanisme de traçabilité | Références |
|---|---|---|
| Traces d'exécution | Chaque appel d'un agent IA vers un modèle ou un outil enregistre l'identifiant de l'agent IA, l'identité de l'usager servi, l'outil appelé, les données consultées et le résultat ; le format OpenTelemetry est candidat (`DA-28`) | `IA-05`, `QUA-06`, `SEC-08`, `RES-08` |
| Intégrité et conservation | Les journaux sont scellés ou stockés en écriture seule sur une durée fixée par type d'événement (`DA-25`) | `SEC-13`, `SEC-14` |
| Citation vérifiable | Chaque fragment issu de la base de connaissance fédérée conserve le lien vers la ressource d'origine, sa date, son niveau de validation et son producteur | `AGT-07`, `DAT-03`, `MOD-12` |

## Les six indicateurs suivis en exploitation

La spécification [Sécurité, sûreté et supervision humaine de l'IA](human-oversight-and-safety.md) définit six indicateurs suivis en continu pour détecter toute dérive dès l'exploitation.

| Indicateur | Ce qu'il mesure | Action déclenchée en cas de dérive |
|---|---|---|
| Part des appels bloqués par les filtres | Tentatives de contournement, injections de consignes, sorties bloquées | Alerte de sécurité et examen des journaux |
| Taux de réponses sans source ou contredites | Dégradation de la base de connaissance ou comportement anormal du modèle | Suspension de l'agent IA si le seuil est dépassé |
| Temps de réponse et coût par demande | Dépassement des plafonds ou boucle entre sous-agents IA | Limitation du débit ou interruption de l'exécution |
| Part des actions validées sans correction | Pertinence des dossiers et propositions préparés par l'agent IA | Révision des consignes ou du jeu d'essai |
| Nombre de recours ou escalades demandés | Difficulté ou insatisfaction des usagers face au service | Vérification du canal conversationnel |
| Incidents en langues nationales | Erreurs de reconnaissance vocale, de synthèse vocale ou de traduction | Suspension sur la langue touchée et réévaluation |

## Campagnes d'essais et évaluation en langues nationales

| Vérification | Périmètre et moment | Références |
|---|---|---|
| Homologation préalable et jeux d'essai | Avant l'ouverture puis avant tout changement de modèle ou de consignes, sur les cas propres au domaine et sur le niveau de risque (Faible, Moyen, Élevé) | `AGT-05`, `AGT-11`, `SUR-10`, `SUR-11` |
| Évaluation en langues nationales | Pour les services vocaux ou textuels en éwé, kabiyè et autres langues nationales, évaluation dédiée par langue via le banc d'évaluation des modèles et le projet Voix du Togo (au moins 50 heures de voix validées et 6 000 phrases traduites par langue) | `A1`, `ARC-09`, `PAT`, `SUR-12` |
| Gestion des incidents | Suspension immédiate d'un agent IA à risque élevé en cas d'incident, déclaration au régulateur et conservation de la trace complète pour enquête | `SUR-14`, `SUR-15`, `SUR-16` |
