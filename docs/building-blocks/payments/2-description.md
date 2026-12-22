# 2. Description

## 2.1 Objet

Créer une demande de paiement, la faire régler, confirmer le règlement au service, verser des sommes en nombre, rapprocher et rembourser.

## 2.2 Différence avec la brique GovStack correspondante

La brique Payments de GovStack couvre les mêmes sens de paiement. La présente fiche insiste sur la monnaie mobile et l'USSD, sur le règlement en point relais, et sur la position des agents IA.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Opérateur** | Exploite le point d'entrée, tient le registre des opérations |
| **[Trésor public]** | Reçoit les fonds, tient la comptabilité |
| **Prestataire de paiement** | Exécute l'opération : opérateur de monnaie mobile, banque |
| **Service** | Demande un encaissement ou un versement |
| **Payeur, bénéficiaire** | Personne ou entreprise |

## 2.4 Vue d'ensemble

```
 Service ──► brique Paiement ──► prestataire A (monnaie mobile)
   ▲              │         ├──► prestataire B (banque, carte)
   │ confirmation │         └──► [plateforme interopérable]
   └──────────────┘
                  └──► rapprochement ──► comptabilité publique
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **Identité** | L'identifiant dérivé du payeur ou du bénéficiaire | Rien |
| **Registres** | La vérification des bénéficiaires d'un versement | Rien |
| **Notification** | L'envoi des reçus | Les événements de paiement |
| **Démarches** | La référence du dossier | La confirmation du règlement |

## 2.6 Hors périmètre

* Tenue de comptes et émission de monnaie électronique (prestataires agréés).
* Calcul du montant dû (service demandeur).
* Recouvrement forcé.
