# 8. API de service

## 8.1 Interfaces offertes

Contrat commun, que chaque registre décline. Appels par le RSIA.

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/existences` | POST | Demander si un enregistrement existe |
| `/verifications` | POST | Comparer des valeurs déclarées aux valeurs enregistrées |
| `/questions` | POST | Poser une question calculée |
| `/lectures` | POST | Lire les champs demandés et autorisés |
| `/enregistrements/{reference}` | GET | Lire un enregistrement complet, pour la personne concernée et les services qu'un texte désigne |
| `/enregistrements/{reference}/consultations` | GET | Lister les consultations, pour la personne concernée |
| `/recherches` | POST | Rechercher une personne à partir de critères, si le registre l'offre |
| `/abonnements` | POST | S'abonner aux événements de références connues |
| `/abonnements/{id}` | DELETE | Se désabonner |
| `/rectifications` | POST | Demander une rectification |
| `/rectifications/{id}` | GET | Suivre une demande de rectification |

Le point d'accès appelé fixe le niveau de la réponse. Le RSIA et le teneur peuvent ainsi ouvrir ou fermer chaque niveau séparément. Pour la personne concernée, `{reference}` prend la valeur `moi` : son enregistrement est déduit de son authentification.

Interfaces communes, offertes une fois par le coordinateur :

| Point d'accès | Méthode | Rôle |
|---|---|---|
| `/registres` | GET | Rechercher un registre |
| `/registres/{id_registre}` | GET | Lire la fiche d'un registre |
| `/referentiels/{id}` | GET | Télécharger un référentiel |
| `/referentiels/{id}/codes/{code}` | GET | Lire un code |

Définition complète : `openapi/registres.openapi.yaml` *(à joindre)*.

Exemple : un service demande si une personne est majeure. Les identifiants sont fictifs.

```json
{
  "id_demande": "6f1c2a9e-4b7d-4c1e-9a52-2f0d8e7b3c11",
  "id_droit": "etat-civil-0042",
  "niveau": "question",
  "designation": { "type": "identifiant_derive", "valeur": "b7Qe91xT", "secteur": "transports" },
  "finalite": "inscription_permis",
  "question": { "code": "majeure" }
}
```

```json
{
  "id_demande": "6f1c2a9e-4b7d-4c1e-9a52-2f0d8e7b3c11",
  "registre": "etat-civil",
  "niveau": "question",
  "date_valeur": "2026-12-22",
  "horodatage": "2026-12-22T09:14:22Z",
  "resultat": "oui"
}
```

La date de naissance n'est pas transmise. La réponse est signée par le RSIA comme tout message (ECH-EXT-03) ; le consommateur la conserve comme preuve.

## 8.2 Interfaces exigées

De la brique Échange de données : transport et événements. De la brique Identité : `/correspondances`, lorsque le consommateur relève d'un autre secteur.

## 8.3 Codes d'erreur

| Code | Sens |
|---|---|
| `tg_enregistrement_inconnu` | Aucun enregistrement ne correspond |
| `tg_enregistrement_clos` | L'enregistrement est clos ou annulé à la date demandée |
| `tg_convention_absente` | Aucune convention ne couvre cette demande |
| `tg_droit_expire` | Le droit d'accès est expiré, suspendu ou retiré |
| `tg_niveau_non_autorise` | Le droit d'accès n'ouvre pas ce niveau, ou ne l'ouvre pas aux agents IA |
| `tg_champ_non_autorise` | Un des champs demandés n'est pas autorisé |
| `tg_question_inconnue` | Le registre n'offre pas cette question, ou le droit d'accès ne l'ouvre pas |
| `tg_finalite_non_autorisee` | La finalité est absente ou diffère de celle du droit d'accès |
| `tg_accord_absent` | L'accord de la personne est exigé et n'est pas joint |
| `tg_criteres_insuffisants` | La recherche ne contient pas tous les critères exigés |
| `tg_plafond_depasse` | Le plafond du droit d'accès ou la limite de vérifications est atteint |
| `tg_correspondance_non_autorisee` | La correspondance entre les deux secteurs n'est pas prévue (code de la brique Identité) |

## 8.4 Attestations vérifiables (facultatif)

Un registre qui délivre des attestations utilise les interfaces des normes, sans ajout propre à la brique.

| Interface | Norme | Offerte par |
|---|---|---|
| `/.well-known/openid-credential-issuer` et point d'accès de délivrance | OpenID4VCI 1.0 | Registre qui délivre |
| Liste d'états | Token Status List | Registre qui délivre |
| Demande et réponse de présentation | OpenID4VP 1.0 | Service qui vérifie |

## 8.5 Outils MCP

Outils que le serveur MCP de la brique propose aux agents IA. Les niveaux sont ceux de la brique Concepteur d'agents et de MCP.

| Outil | Rôle | Niveau | Jeton |
|---|---|---|---|
| `chercher_registre` | Chercher un registre et lire sa fiche | `lecture` | Aucun, certificat de l'agent IA |
| `lire_referentiel` | Lire un référentiel commun ou un code | `lecture` | Aucun, certificat de l'agent IA |
| `verifier_existence` | Demander si un enregistrement existe | `lecture` | Délégué ou propre |
| `verifier_valeurs` | Comparer des valeurs déclarées | `lecture` | Délégué ou propre |
| `poser_question` | Poser une question calculée | `lecture` | Délégué ou propre |
| `lire_champs` | Lire des champs, si le droit d'accès l'autorise expressément | `lecture` | Délégué ou propre |
| `lister_consultations` | Lire la liste des organismes qui ont interrogé les données de l'usager | `lecture` | Délégué |
| `preparer_rectification` | Préparer une demande de rectification, que son auteur confirme | `ecriture` | Délégué ou propre |

Ne sont pas exposés aux agents IA : la recherche d'une personne, le niveau `complet`, les droits d'accès, les abonnements, l'écriture dans un registre et la délivrance d'attestations.
