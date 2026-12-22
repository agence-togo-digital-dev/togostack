# 7. Modèle de données

## 7.1 Diagramme des entités

```mermaid
erDiagram
    ESPACE ||--|{ REGISTRE_SECTORIEL : heberge
    ESPACE ||--o{ ACTEUR_CERTIFIE : admet
    ACTEUR_CERTIFIE ||--o{ LOGICIEL_CERTIFIE : utilise
    ACTEUR_CERTIFIE ||--o{ PROFESSIONNEL : emploie
    PERSONNE ||--|| DOSSIER_PARTAGE : possede
    DOSSIER_PARTAGE ||--o{ DONNEE : contient
    PROFESSIONNEL ||--o{ DONNEE : produit
    PERSONNE ||--o{ ACCORD : donne
    DOSSIER_PARTAGE ||--o{ ACCES : trace
    PROFESSIONNEL ||--o{ ACCES : effectue
```

## 7.2 Où réside chaque entité

| Entité | Détenue par | Conservée par la brique |
|---|---|---|
| Registres sectoriels | Ministère sectoriel | Oui |
| Dossier partagé, résumé | La personne ; garde confiée au ministère | Oui |
| Dossier détaillé de l'établissement | L'établissement | Non : référencé |
| Accord, journal des accès | La personne | Oui |
| Certification | Organisme de certification | Oui, catalogue des acteurs |

## 7.3 Objets

Pour la santé, les objets sont les ressources FHIR, non redécrites : `Patient`, `Practitioner`, `Organization`, `Encounter`, `Condition`, `AllergyIntolerance`, `MedicationRequest`, `Immunization`, `Observation`, `DocumentReference`, `Consent`, `AuditEvent`. Un profil togolais en précise l'usage.

**Acteur certifié**

| Champ | Type | Présence | Description |
|---|---|---|---|
| `id_acteur` | chaîne | toujours | Identifiant |
| `type` | chaîne | toujours | `etablissement`, `professionnel`, `editeur`, `agent_ia` |
| `secteur` | chaîne | toujours | Espace de rattachement |
| `logiciels` | liste | si pertinent | Logiciels certifiés utilisés |
| `perimetre` | liste | toujours | Services de l'espace ouverts à l'acteur |
| `certification` | objet | toujours | Référence, date, échéance |
| `statut` | chaîne | toujours | `test`, `production`, `suspendu`, `retire` |
