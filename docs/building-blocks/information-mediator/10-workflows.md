# 10. Enchaînements — Médiateur d’échange

> **Identifiant :** `togostack-bb-mediateur` · **Version source :** `v0.1.0` · **État A3 :** `Projet` · **Disponibilité :** `Documentée`

## 9.1 Adhésion et publication

1. Le membre soumet les informations nécessaires à son admission.

2. L'autorité habilitée valide l'adhésion et le rattachement du point d'échange.

3. Le membre inscrit son application et établit les identités techniques nécessaires.

4. Le fournisseur publie son contrat et active les opérations autorisées.

5. Le consommateur découvre le service et formule une demande d'accès.

6. Le fournisseur valide la demande après les formalités de partage requises ; l'autorisation technique devient active et le changement est tracé.

## 9.2 Consultation interadministrations : cas fictif

![Séquence d'échange interadministrations via le Médiateur d'échange](assets/mediator-exchange-sequence.png)

Une administration A instruit une démarche et consulte un référentiel tenu par une administration B.

Le même parcours s'applique à un agent agissant pour un usager, avec un contexte délégué vérifiable. Si le fournisseur ne peut pas vérifier les droits nécessaires, il refuse l'opération.

## 9.3 Révocation et incidents

| Situation | Résultat attendu | Reprise |
|---|---|---|
| Application sans droit | Refus avant transmission métier | Demande d'accès régulière |
| Certificat invalide ou révoqué | Refus technique ; alerte selon politique | Renouvellement ou rétablissement autorisé |
| Fournisseur indisponible | Erreur corrélée, sans faux succès | Réessai contrôlé par le consommateur |
| Réponse perdue après écriture | État métier incertain, pas de relance aveugle | Vérification métier / clé d'idempotence si prévue |
| Configuration centrale indisponible | Continuité limitée à la validité des informations de confiance | Resynchronisation ; refus à expiration |
| Livraison événementielle échouée | Statut par abonné, reprise selon politique | Réessai ou traitement d'échec documenté |

---

[Retour à l'accueil de la brique Médiateur d’échange](README.md)
