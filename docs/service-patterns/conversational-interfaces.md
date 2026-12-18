# Interfaces conversationnelles

`togostack-patrons` · Version `0.2.0` · État : `Projet` · Mise à jour : `18/12/2026`

## P-08 Dialoguer avec un agent IA

Un agent IA peut informer l'usager, l'aider à remplir sa démarche ou à suivre sa demande ; il le fait selon des règles fixes.

| Règle | Ce qu'elle veut dire |
|---|---|
| Il se présente | L'usager sait dès le premier message qu'il échange avec un agent IA (`AGT-09`). |
| Il cite ses sources | Une réponse sur une règle ou une démarche renvoie à la fiche ou au texte dont elle est tirée. |
| Il propose, l'usager décide | L'agent IA peut pré-remplir ; l'usager relit et valide avant tout dépôt, paiement ou signature. |
| Il passe la main | L'usager peut à tout moment demander un interlocuteur humain ; la conversation est alors transmise, pour qu'il n'ait pas à tout répéter. |
| Il reconnaît ses limites | Quand il ne sait pas, il le dit et oriente. |
| Il n'est jamais obligatoire | La démarche reste réalisable sans lui (`QUA-04`, `IA-08`). |

## La voix

La voix rend le service accessible aux personnes qui lisent difficilement ou qui préfèrent parler.

- Un agent IA peut comprendre une question posée oralement et y répondre à voix haute, dans les langues qu'il prend en charge.
- Le serveur vocal interactif d'un centre de contact suit les mêmes états de démarche que les autres canaux.
- Une démarche faite par la voix s'achève par un récapitulatif lu à l'usager, qui le confirme avant le dépôt.
- La reconnaissance et la synthèse vocales dans les langues nationales sont évaluées par langue, comme tout agent IA ([Sécurité, sûreté et supervision humaine de l'IA](../ai-native/human-oversight-and-safety.md)).

## Règles des interfaces conversationnelles et vocales

| Réf. | Niveau | Règle | Vérification | Origine |
|---|---|---|---|---|
| `PAT-08` | DOIT | Un agent IA qui dialogue avec un usager DOIT appliquer les règles du patron P-08 : se présenter, citer ses sources, passer la main à un humain sur demande. | Test | `AGT-09` |
| `PAT-09` | NE DOIT PAS | Un agent IA NE DOIT PAS faire de dépôt, de paiement ou de signature sans validation de l'usager. | Test | `P5` |
| `PAT-15` | DOIT | Une démarche faite par la voix DOIT s'achever par un récapitulatif que l'usager confirme. | Test | Nouveau |
