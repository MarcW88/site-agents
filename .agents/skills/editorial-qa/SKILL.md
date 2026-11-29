---
name: editorial-qa
description: Dernière validation avant publication des contenus révisés du site défini dans site-profile.md.
license: MIT
---

# Contrôle qualité éditorial

Utiliser en dernière étape. Limiter les interventions aux erreurs mineures immédiatement corrigeables.

## Validation 1 — Intention

PASS si :
- la page répond à une intention principale claire ;
- la réponse ou l’aide à la décision arrive assez tôt ;
- les sections sans apport ont été supprimées.

## Validation 2 — Valeur éditoriale en affiliation

PASS si :
- le contenu apporte clairement davantage que les descriptions du fabricant ou du marchand ;
- les recommandations présentent leurs critères et leurs limites ;
- la page apporte une valeur propre au-delà des liens affiliés ;
- toute expérience directe revendiquée est réelle.

## Validation 3 — Exactitude factuelle

PASS si :
- les caractéristiques produit importantes sont vérifiées ;
- les affirmations incertaines sont nuancées ou retirées ;
- les prix sont présentés comme susceptibles d’évoluer ;
- les comparaisons sont étayées ou clairement présentées comme un avis éditorial.

## Validation 4 — Langue naturelle

PASS si :
- le texte paraît naturel dans la langue éditoriale indiquée dans `site-profile.md` ;
- le texte est exempt d’accumulations visibles de formulations génériques d’IA ;
- le rythme des phrases et paragraphes varie naturellement ;
- le vocabulaire produit reste mesuré ;
- l’introduction et la conclusion apportent de l’information.

## Validation 5 — Préservation du SEO

PASS si :
- l’intention principale et le sujet sont préservés ;
- le titre, le H1 et le sujet principal sont cohérents ;
- les liens internes gardent leur logique ;
- aucun nouveau chevauchement d’intention ne crée de cannibalisation ;
- les termes pertinents sont intégrés naturellement ;
- le texte est exempt de bourrage de mots-clés.

## Validation 6 — Utilité pour le lecteur

Poser la question finale :

**La page resterait-elle utile si tous les liens affiliés disparaissaient ?**

Si la réponse est non : FAIL.

Vérifier aussi :
- Le lecteur peut-il faire un meilleur choix après avoir lu la page ?
- La page indique-t-elle quand un autre produit convient mieux ?
- Les détails concrets sont-ils plus faciles à trouver qu’avant la révision ?
- La révision apporte-t-elle de véritables informations au lecteur ?

## Gate 7 — Décision d'image éditoriale

Pour les contenus du site défini dans `site-profile.md`, exécuter `.agents/skills/editorial-image-planner/SKILL.md` après la rédaction et avant la publication.

PASS lorsque l'une des deux décisions est explicitement prise :

- `NOT_NEEDED` : aucune image générée n'apporte assez de valeur à la page ;
- une requête est créée dans le dossier des demandes d’images défini par le site avec un statut cohérent (`PENDING` pour une illustration générique à faible risque, `BLOCKED` lorsqu'une vraie image est nécessaire).

Ne jamais créer une image IA uniquement pour remplir la page. Ne jamais utiliser une image générée comme preuve d'un test, comme photo fidèle d'un produit précis, comme capture d'interface ou comme représentation de marque.

## Livrable final

### PASS
Indiquer :
- le statut PASS ;
- les trois améliorations principales ;
- les risques mineurs restants.

### FAIL
Indiquer :
- le statut FAIL ;
- les validations en échec ;
- les points bloquants concrets ;
- le skill à reprendre.

Un FAIL ne déclenche jamais automatiquement une réécriture complète.
