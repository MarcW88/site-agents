---
name: arborescence-router
description: Aiguiller une arborescence ou une liste d’URL vers les workflows éditoriaux du site, puis traiter les pages individuellement.
---

# Aiguiller une arborescence

1. Afficher le dépôt courant avec `git remote get-url origin`. Vérifier à la racine du dépôt la présence de `agents.lock` et `editorial-execution.json`. Si le distant est introuvable ou si un fichier manque, arrêter avec **BLOQUÉ — pas un dépôt de site**.
2. Lire les instructions du dépôt, `site-profile.md`, `editorial-execution.json`, `page-types.json` et le plan existant. Depuis la racine, passer la liste JSON sur stdin à `scripts/plan.py`, fourni par le skill. Une entrée est soit une URL, soit un objet avec `url` et éventuellement `title`. Fournir `done: true` uniquement après vérification de la PR correspondante. Le mode `--preview` affiche le plan sans écrire.
3. Vérifier le plan produit dans `.content/plan/arborescence.md`. La racine, les URL avec descendants et les titres désignant tout le site ou plusieurs catégories sont des HUB, ajoutés automatiquement aux `ignored_paths`. Les hubs suivent le rendu du site ou l’édition HTML manuelle selon sa source de vérité. Les pages HTML suivies hors de la liste sont signalées HORS LISTE. Les rapprochements de slug et de titre sont signalés DOUBLON. Les cas À TRANCHER et DOUBLON donnent une raison. Ces quatre états excluent le traitement éditorial automatique.
4. Le routeur lit les motifs `paths`, puis les surcharges facultatives sous `## Typage` de `site-profile.md` et enfin les règles par défaut du titre. Écrire chaque surcharge sur une ligne `- type: indice du titre`, où `type` est une clé de `page-types.json`. Cette surcharge s’applique aux routes non couvertes. Pour chaque ligne À FAIRE dont le type est établi, compléter la couverture et l’activation de la rubrique au besoin, avec les paramètres d’exécution du site. Vérifier la couverture unique et la séparation entre sources et pages.
5. Traiter les lignes À FAIRE une par une, dans leur propre PR en brouillon. Une page existante part en AUDIT puis contenu selon la décision. Une page absente part en création. Pour Confiance, l’audit des affirmations fait partie du workflow de contenu. Conserver les preuves et la trace, rendre le HTML, puis appliquer PUBLISH_REVIEW ou le contrôle final prévu par le workflow. Respecter les décisions humaines et la directive d’indexation. Une fois la PR et ses preuves prêtes, passer la ligne à FAIT dans le plan de cette PR.

## Prochaine étape

Terminer chaque réponse par une section « Prochaine étape ». Si la suite est déterminée, donner le message exact à envoyer dans un bloc de code. Si des décisions sont nécessaires, lister chaque décision et ses choix possibles.

Après avoir rédigé une page et préparé sa PR pour validation, donner ce message à envoyer, avec le numéro réel de la PR :

```text
Page validée. OK fusion PR #N. Page suivante.
```

Quand le plan est terminé, conclure la section par « Plan terminé. ».
