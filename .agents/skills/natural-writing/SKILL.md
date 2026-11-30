---
name: natural-writing
description: Corriger les formulations artificielles dans la langue éditoriale du site en préservant les faits, l’intention de recherche et les détails utiles.
license: MIT
---

# Écriture naturelle

Utiliser après la révision de fond et la vérification factuelle. Ce travail relève de la révision éditoriale. Il exclut la détection de textes générés et le contournement des outils de détection.

## Règle principale

Modifier uniquement les passages réellement artificiels, génériques ou répétitifs. Conserver les phrases concrètes et justes.

## Formulations fréquentes sur le site

Signaler et corriger selon le contexte :
- les introductions qui reformulent le titre ;
- les ouvertures « Que vous… ou que vous… » ;
- « Il est important de savoir que… » ;
- « Dans le monde de… » ;
- les constructions « Non seulement X, mais aussi Y » lorsqu’elles n’apportent rien ;
- l’accumulation de « de plus », « par ailleurs », « toutefois » ou « en bref » ;
- les sections de longueur et de structure exactement identiques ;
- les trois avantages suivis de trois inconvénients par simple souci de symétrie ;
- les appréciations génériques telles que « excellent », « impressionnant » ou « polyvalent » sans preuve ;
- les phrases qui présentent chaque option comme « idéale » ou « parfaite » ;
- les conclusions qui répètent toute la page ;
- les formulations grandiloquentes là où un fait concret serait plus informatif ;
- l’excès de libellés en gras et de listes à puces ;
- les constructions d’opposition répétitives ;
- le ton artificiellement enthousiaste à propos des produits.

## Style dans la langue éditoriale du site

Privilégier :
- les formulations concrètes ;
- un ton sobre ;
- une expertise exprimée simplement ;
- les réponses directes aux questions pratiques ;
- une variation naturelle de la longueur des phrases ;
- les termes techniques utiles et les mots courants dès qu’ils suffisent.

Éviter le ton parlé forcé. Garder une langue naturelle, soignée et adaptée au contexte.

## Préservation du SEO

Pendant cette passe :
- garder les types de produits importants et les termes de recherche pertinents, même lorsqu’ils se répètent ;
- ne modifier une affirmation factuelle qu’après vérification ;
- modifier les titres uniquement lorsqu’ils sont artificiels ou inadéquats sur le fond ;
- éviter d’ajouter de nouvelles affirmations ;
- conserver les liens internes et les noms de produits.

## Procédure de réécriture

1. Repérer les passages problématiques.
2. Déterminer pourquoi ils paraissent artificiels.
3. Faire des retouches minimales et ciblées.
4. Relire pour vérifier le rythme et les répétitions.
5. Vérifier que le sens, le niveau de preuve et l’intention de recherche sont conservés.

## Livrable

Pour un audit :
- extrait ;
- type de formulation ;
- gravité : élevée, moyenne ou faible ;
- modification recommandée.

Pour une réécriture :
- passage révisé complet ;
- bref récapitulatif des modifications.

Aucun score prétendant établir qu’un texte a été rédigé par une IA.

## Trace éditoriale obligatoire

Appliquer chaque point de `checklist.json`, dont les valeurs indiquent les passages sources. Dans l’étape de ce skill, remplir `findings` avec un objet par identifiant de la checklist.

- `{"status":"ABSENT"}` si le point a été vérifié et que le cas est absent ou sans objet.
- `{"status":"CORRIGÉ","avant":"extrait exact","après":"extrait exact"}` si une correction a été apportée. L’extrait avant doit avoir disparu et l’extrait après doit figurer dans le texte visible final. Pour une suppression, citer le passage avant et le contexte visible tel qu’il apparaît après la suppression.
- `{"status":"CONSERVÉ","raison":"motif précis"}` si un passage a été conservé, avec justification.
