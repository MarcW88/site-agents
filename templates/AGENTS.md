# Instructions du dépôt

Pour toute arborescence ou liste de pages, utiliser .agents/skills/arborescence-router/SKILL.md.

## Vérifier la PR après chaque push

Lire le résultat de **check-site-agents** après chaque push sur une PR. Si le contrôle est rouge, lire l’erreur, reprendre la passe en cause sur la page, corriger la trace à partir du travail réellement effectué, repousser et relire le résultat. Faire au maximum trois tentatives. Si le contrôle reste rouge, répondre **BLOQUÉ** avec l’erreur exacte et le lien du run. Répondre **FAIT** uniquement si le dernier run de la PR est vert.

## Prochaine étape

Terminer chaque réponse par une section « Prochaine étape ». Si la suite est déterminée, donner le message exact à envoyer dans un bloc de code. Si des décisions sont nécessaires, lister chaque décision et ses choix possibles.

Après avoir rédigé une page et préparé sa PR pour validation, donner ce message à envoyer, avec le numéro réel de la PR :

```text
Page validée. OK fusion PR #N. Page suivante.
```

Quand le plan est terminé, conclure la section par « Plan terminé. ».
