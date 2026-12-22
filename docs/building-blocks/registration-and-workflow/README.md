# Brique Démarches et workflow

> **Statut :** validée, version 1.0, 22 décembre 2026. Version V1 adoptée.
> Les mentions entre crochets `[ ]` sont des valeurs à fixer.

La brique Démarches et workflow permet à une administration de mettre une démarche en ligne sans développement propre, et à l'usager de la déposer, de la suivre, de l'annuler ou de contester la décision par le canal de son choix.

## Fiche d'identité

| | |
|---|---|
| **Code** | `DEM` |
| **Opérateur** | ATD, opérateur de la plateforme des services publics |
| **Autorités de contrôle** | ATD, régulateur de la digitalisation de l'État ; ANCy ; IPDCP |
| **Version** | 1.0 |
| **Dépend de** | Identité, Échange de données (RSIA), Registres et référentiels, Signature électronique, Paiement, Notification et messagerie, Archivage |
| **Utilisée par** | Administrations qui offrent une démarche ; Concepteur d'agents et de MCP |

## Choix d'architecture

1. **Une démarche est décrite, pas programmée.** Formulaire, pièces, règles, étapes et délais forment une définition que la plateforme exécute.
2. **Dites-le-nous une fois.** Une pièce qu'un registre peut attester n'est pas demandée à l'usager.
3. **Un dossier unique, quel que soit le canal** : web, mobile, USSD, guichet ou agent IA.
4. **Une personne décide, et sa décision peut être contestée.** Un agent IA ou un automate prépare ; un agent public décide. L'usager peut demander un réexamen.
