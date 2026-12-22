# 2. Description

## 2.1 Objet

Définir une démarche, recevoir une demande, l'instruire par étapes, décider, délivrer l'acte et informer l'usager. Permettre à l'usager d'annuler sa demande ou de contester la décision.

## 2.2 Différence avec la brique GovStack correspondante

GovStack sépare Registration (dépôt) et Workflow (instruction). La présente fiche les réunit, car la plateforme des services publics porte les deux, et y ajoute le dépôt par un agent IA, l'annulation et le recours.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **ATD** | Opère la plateforme et le catalogue des démarches |
| **Administration responsable** | Définit la démarche, instruit, décide |
| **Usager** | Dépose et suit sa demande ; peut l'annuler ou contester la décision |
| **Agent de guichet** | Dépose, annule ou conteste pour un usager, en mode assisté |
| **Instructeur** | Agent public qui traite le dossier et signe la décision |
| **Agent public chargé du réexamen** | Traite un recours ; il n'a pas pris part à la première décision |

## 2.4 Vue d'ensemble

```
 Définition ─► Dépôt ─► Contrôles ─► Paiement ─► Instruction ─► Décision ─► Acte
 (formulaire,  (usager, (registres)  (PAI)       (étapes,       (humaine)   (SIG, ARC)
  règles)       guichet,                          délais)
                agent IA)                 Notification à chaque étape (NOT)

 Annulation : possible du dépôt jusqu'à la décision ─► dossier clos
 Recours    : décision contestée ─► réexamen par un autre agent public ─► nouvelle décision
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Identité** | Authentification, mandat, jeton délégué, jeton propre des agents IA sans usager, correspondance entre secteurs | Le niveau exigé par démarche |
| **Registres, Échange** | Vérifications à la place des pièces | Rien |
| **Paiement** | Encaissement et remboursement des frais | La référence du dossier, la demande de remboursement |
| **Signature** | Signature de l'usager, cachet de l'acte | Les documents à signer |
| **Notification** | Envoi des messages | Les événements du dossier |
| **Archivage** | Conservation | Les dossiers clos et les actes |
| **Concepteur d'agents et de MCP** | Les règles communes des serveurs MCP | Les outils décrits en 8.4 |

## 2.6 Hors périmètre

* Applications métier lourdes des administrations : elles se raccordent, elles ne sont pas remplacées.
* Décision de fond : elle appartient à l'administration.
* Recours devant le juge : la brique indique cette voie à l'usager, sans la traiter.
