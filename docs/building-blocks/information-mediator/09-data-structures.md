# 9. Structures de données — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

Le modèle ci-dessous décrit les ressources logiques minimales, pas une base physique imposée. Les identifiants sont stables ; les références doivent rester cohérentes. Les champs additionnels dépendent du profil et du contrat final.

| Ressource | Attributs minimaux | Règle |
|---|---|---|
| Instance | instanceId, name, status | Domaine de confiance unique |
| Member | instanceId, memberClass, memberCode, name, status | Identité composite unique |
| Application | memberId, applicationCode, name, status | Rattachée à un membre |
| Service | applicationId, serviceCode, version, description, contractRef, status | Contrat versionné |
| Operation | serviceId, method, path, enabled | Opération explicitement publiée |
| AccessGrant | consumerId, serviceId, operations, status, approvedBy, decisionRef, validFrom, validUntil | Accord du fournisseur ; échéance selon convention |
| TrustCredential | ownerId, credentialRef, fingerprint, status, validity | Ne stocke pas la clé privée dans le catalogue |
| ExchangeRecord | exchangeId, consumerId, serviceId, requestAt, responseAt, outcome, proofRef | Corrélation requête/réponse |
| AuditEvent | eventId, actorId, action, targetId, timestamp, outcome | Accès restreint |
| EventType / Subscription | roomId, eventType, schemaRef ; subscriberId, endpoint, status | Si profil événementiel |
| EventRecord | eventId, type, publisherId, createdAt, deliveryStatus | Si profil événementiel |

Relations : un membre possède plusieurs applications ; une application peut offrir plusieurs services ; un service expose des opérations ; les consommateurs obtiennent des autorisations distinctes ; un échange référence une application et une opération. Les schémas JSON Schema formels constituent la pièce 4 du dossier.

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
