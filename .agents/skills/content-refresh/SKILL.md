---
name: content-refresh
description: Déterminer comment corriger le contenu d’une page classée UPDATE en limitant la réécriture à ce qui est nécessaire.
license: MIT
---

# Révision de contenu

Utiliser uniquement après une décision UPDATE de `content-audit`.

## Principe

Conserver ce qui fonctionne. Corriger le problème en limitant la réécriture à ce qui est nécessaire.

## Diagnostic

Classer la cause principale :

- **Dérive d’intention :** la page ne répond plus à la requête.
- **Faible valeur :** l’information est correcte mais superficielle et aide peu à décider.
- **Duplication du discours marchand :** le contenu dépend trop des descriptions des fabricants ou des marchands.
- **Obsolescence :** les caractéristiques, la disponibilité, les modèles, les compatibilités ou les conseils sont dépassés.
- **Structure faible :** les informations cruciales arrivent trop tard ou sont dispersées.
- **Cannibalisation :** une autre URL couvre la même intention.
- **Prose générique :** le texte est long et contient peu d’informations concrètes.
- **Manque de preuves :** les affirmations produits ou les recommandations sont insuffisamment étayées.

## Niveau de révision

### Révision légère
Pour les petites mises à jour, les passages faibles ou les réponses manquantes. Conserver au moins 70 % du contenu utile.

### Révision majeure
Pour une bonne URL dont le contenu présente des lacunes structurelles. Reconstruire les sections en conservant les passages solides, les titres qui ont fait leurs preuves et les liens internes pertinents.

### Réécriture complète
Uniquement si le texte actuel est en grande partie redondant, générique ou mal ciblé. Préserver l’URL et l’intention de recherche, sauf décision contraire explicite.

## Améliorations obligatoires

La page révisée doit clarifier les points pertinents parmi les suivants :
- ce qu’est précisément le produit ou le type de produit ;
- à qui il convient ;
- quand il vaut mieux choisir une alternative ;
- les principales différences avec les alternatives pertinentes ;
- les limites pratiques ;
- la compatibilité, lorsqu’elle est pertinente, selon les exemples de `site-profile.md` ;
- l’entretien et l’usage, uniquement si ces précisions aident à choisir ;
- les affirmations issues de sources primaires et celles issues de retours d’utilisateurs ou d’une synthèse.

## À éviter

- Ajouter des FAQ uniquement pour le SEO.
- Remplacer tous les titres parce qu’un modèle les juge « meilleurs ».
- Forcer toutes les variantes de mots-clés.
- Remplacer des informations concrètes par un texte fluide mais vague.
- Supprimer sans raison des passages existants qui contribuent au classement.

## Livrable

Fournir d’abord un **plan de révision** indiquant :
1. ce qui est conservé ;
2. ce qui est supprimé ;
3. ce qui est réécrit ;
4. les nouvelles informations nécessaires ;
5. les affirmations à vérifier d’abord ;
6. le niveau de révision recommandé.
