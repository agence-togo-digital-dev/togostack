# 2. Description

## 2.1 Objet

Créer une signature ou un cachet, horodater, vérifier, et tenir la liste des prestataires de confiance admis.

## 2.2 Différence avec la brique GovStack correspondante

La brique e-Signature de GovStack traite la signature des personnes. La présente fiche ajoute le cachet des administrations, le code de vérification imprimé et la position des agents IA.

## 2.3 Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **CDA** | Opère la PKI gouvernementale ; certifie les prestataires de confiance destinés au grand public |
| **Prestataire de confiance** | Délivre des certificats et opère un service de signature |
| **Signataire** | Personne qui signe, authentifiée par TogoConnect |
| **Administration** | Titulaire d'un cachet |
| **Vérificateur** | Toute personne ou machine qui contrôle un document |
| **ANCy** | Fixe et contrôle les exigences de sécurité |

## 2.4 Vue d'ensemble

```
 Service ──► brique Signature ──► TogoConnect (le signataire s'authentifie)
                  │
                  ├─► dispositif protégé : la clé signe l'empreinte du document
                  ├─► horodatage
                  └─► document signé  ──►  vérification (en ligne ou par code imprimé)
```

## 2.5 Dépendances

| Brique ou infrastructure | Ce que la brique en consomme | Ce qu'elle lui fournit |
|---|---|---|
| **PKI gouvernementale** | Certificats, listes de révocation | Rien |
| **Identité** | L'identité du signataire et son niveau de garantie | Rien |
| **Échange de données** | Rien | L'horodatage des journaux |
| **Archivage** | Rien | Cachets et horodatages de conservation |

## 2.6 Hors périmètre

* Délivrance des certificats de machines du RSIA (profil PKI du dossier RSIA).
* Conservation à long terme des documents signés (brique Archivage).
* Circuit de visa et de parapheur (brique Démarches et workflow).
