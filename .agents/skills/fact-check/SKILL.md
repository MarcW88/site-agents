---
name: fact-check
description: Vérifier les affirmations sur les produits et la thématique du site lors d’une passe dédiée après la révision de fond.
license: MIT
---

# Vérification factuelle

Cette passe est indépendante de la rédaction. La vraisemblance d’une affirmation ne suffit pas à établir sa fiabilité.

## Affirmations à vérifier systématiquement

- matériaux et revêtements, selon les exemples du `site-profile.md` ;
- contenance, capacité et unités propres à la catégorie, selon ces exemples ;
- compatibilité avec les équipements, selon ces exemples ;
- compatibilité avec les modes de nettoyage, selon ces exemples ;
- sources d’énergie compatibles, selon ces exemples ;
- dimensions et poids ;
- puissance électrique ;
- fonctions de sécurité ;
- pièces fournies ;
- variantes du modèle ;
- garantie lorsqu’elle est mentionnée ;
- affirmations historiques sur les marques ;
- affirmations comparatives telles que plus rapide, plus durable, plus léger ou meilleur ;
- prix et disponibilité lorsqu’ils sont présentés comme actuels.

## Hiérarchie des sources

1. fabricant ou notice officielle ;
2. distributeur officiel ;
3. marchand fiable pour les informations commerciales actuelles ;
4. essais indépendants ou sources spécialisées ;
5. plusieurs sources utilisateurs pour établir des tendances d’usage.

Lorsqu’une source officielle existe, privilégier celle-ci comme source primaire d’une caractéristique produit.

## Procédure

1. Extraire toutes les affirmations vérifiables.
2. Classer chaque affirmation comme fait établi, information à confirmer, comparaison, expérience ou opinion.
3. Trouver une source externe pour chaque affirmation importante.
4. Attribuer un statut :
   - CONFIRMED
   - PARTIAL
   - UNVERIFIED
   - CONTRADICTED
   - OUTDATED
5. Corriger uniquement sur la base de preuves.
6. Rendre l’incertitude visible et laisser les lacunes ouvertes lorsque les sources ne permettent pas de les combler.

## Limite importante

Attribuer les expériences aux utilisateurs qui les rapportent.

« Des utilisateurs signalent que… » peut être justifié après un examen suffisant des sources.
« Nous avons constaté que… » exige un test propre documenté.

## Livrable

Produire un journal de vérification concis :

| Affirmation | Statut | Source | Action |
|---|---|---|---|

Terminer par :
- **Niveau de confiance global**
- **Corrections requises**
- **Affirmations à retirer si elles restent invérifiables**

Exécuter `natural-writing` uniquement après cette passe.
