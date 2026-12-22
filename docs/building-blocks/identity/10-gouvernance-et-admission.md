# 10. Gouvernance et admission

## 10.1 Répartition des responsabilités

| Fonction | Responsable |
|---|---|
| Exploitation de TogoConnect | ATD |
| Identité fondationnelle, registre du NIU | ANID |
| Certificats des machines | CDA |
| Référentiel des niveaux de garantie | ATD, régulateur de la digitalisation de l'État, avec l'ANCy pour la sécurité |
| Nomenclature des secteurs | ATD, après avis de l'IPDCP |
| Autorisation des correspondances entre secteurs | ATD, par convention transmise à l'IPDCP |
| Agent IA sans usager : tâche, données, supervision | Administration responsable de l'agent |
| Contrôle de la protection des données | IPDCP |
| Admission, suspension et retrait | ATD, sur le référentiel fixé par le régulateur |

Un fournisseur d'identité ne fixe pas le référentiel auquel il est soumis.

## 10.2 Admission d'un fournisseur d'identité

La procédure reprend les étapes de l'onboarding du RSIA (document 6) et la procédure d'inscription existante de TogoConnect : demande adressée à l'ATD, avec le nom et le titre du fournisseur, ses points d'accès, son adresse d'état, le niveau de garantie visé et ses logos. Les éléments secrets ne sont pas joints à la demande ; ils sont échangés par un canal sécurisé (SOC-SEC-07).

| Étape | Contenu |
|---|---|
| 1. Demande | Dossier : type de fournisseur, publics visés, moyens d'authentification, niveaux visés |
| 2. Instruction | Vérification de la base légale et des formalités auprès de l'IPDCP |
| 3. Audit | Contrôle de conformité au profil technique et au référentiel des niveaux de garantie |
| 4. Convention | Engagements de disponibilité, de sécurité, de signalement des incidents |
| 5. Test | Raccordement à l'environnement de test, obligatoire avant la production |
| 6. Production | Délivrance du certificat de production, inscription au registre |
| 7. Suivi | Revue annuelle, audit de renouvellement |

## 10.3 Raccordement d'un service

| Étape | Contenu |
|---|---|
| 1. Déclaration | Finalité, attributs demandés, niveau de garantie exigé, correspondances entre secteurs souhaitées |
| 2. Convention | Requise si le service demande le NIU ou une correspondance entre secteurs ; transmise à l'IPDCP |
| 3. Test | Raccordement à l'environnement de test |
| 4. Production | Délivrance du certificat, inscription au catalogue |

## 10.4 Suspension et retrait

Motifs de suspension : incident de sécurité, non-respect de la convention, usage hors finalité, certificat compromis. La suspension est immédiate et se traduit par la révocation du certificat. Le retrait est prononcé après mise en demeure restée sans effet.

## 10.5 Ancrage juridique

| Texte | Apport |
|---|---|
| Loi n° 2020-009 modifiée relative à l'identification biométrique | Fonde le NIU et le rôle de l'ANID |
| Décret n° 2020-093 portant organisation de l'ANID | Attributions de l'ANID |
| Loi n° 2019-014 relative à la protection des données | Formalités, rôle de l'IPDCP |
| Loi n° 2018-026 et arrêté n° 2022-040 | Règles de cybersécurité, rôle de l'ANCy |
| Décret de phase 2 sur l'interopérabilité (en projet) | Peut désigner l'ATD comme opérateur de la fédération et rendre TogoConnect obligatoire |
