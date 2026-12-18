# Principes de conception, accessibilité et inclusion

`togostack-patrons` · Version `0.2.0` · État : `Projet` · Mise à jour : `18/12/2026`

## Six règles de conception

| Règle de conception | Ce qu'elle veut dire |
|---|---|
| Partir de l'usager | Une démarche se conçoit à partir de ce que l'usager veut obtenir, pas de l'organisation de l'administration. |
| Dites-le-nous une fois | Une information déjà détenue par une administration est lue à la source, avec l'accord de l'usager quand il est requis, et affichée pré-remplie. |
| Simple d'abord | Un écran, une question ; des mots courants ; aucune abréviation administrative. |
| Léger | Une page reste utilisable sur un téléphone d'entrée de gamme et à faible débit (`QUA-12`). |
| Accessible | Le niveau AA des règles d'accessibilité WCAG 2.1 (*Web Content Accessibility Guidelines*) est respecté (`QUA-09`). |
| Le même partout | Les mêmes noms, les mêmes étapes et le même système de design sur tous les canaux. |

## Le système de design commun

Les interfaces des démarches utilisent le système de design de l'État : composants, couleurs, typographie, pictogrammes et libellés communs, publiés avec leur code source. Avec lui, l'usager reconnaît un service public, et un éditeur n'a pas à réinventer les composants.

## Les langues

L'interface est en français, et ses textes sont séparés du code pour être traduits dans les langues nationales (`ARC-09`). Les démarches les plus fréquentes sont proposées en priorité en éwé et en kabiyè, puis dans les autres langues du pays selon les usages.

- Une traduction est validée par une personne qui parle la langue, avant publication.
- L'usager choisit sa langue une fois ; le choix est retenu sur tous les canaux.
- Les termes juridiques gardent leur forme française, suivie d'une explication dans la langue de l'usager.

## Règles de conception et de langues

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PAT-12` | DOIT | Une interface destinée aux usagers DOIT utiliser le système de design de l'État. | Revue | Nouveau |
| `PAT-13` | DEVRAIT | Une démarche parmi les plus fréquentes DEVRAIT être proposée en éwé et en kabiyè. | Revue | `ARC-09` |
| `PAT-14` | DOIT | Une traduction DOIT être validée par une personne qui parle la langue avant publication. | Revue | Nouveau |
