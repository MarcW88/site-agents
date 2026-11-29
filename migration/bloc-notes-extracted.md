# Références extraites du socle éditorial

Source : `MarcW88/bloc-notes-numerique@44b6bb4`. Les numéros correspondent aux lignes avant modification.

## `.agents/skills/brand-analysis-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique d'analyse des pages /marques/ de bloc-notes-numeriques.fr. Audite une page ou le cluster, compare les architectures, contrôle intention, valeur affiliée, preuves, factualité, AI-slop et SEO, puis décide KEEP, LIGHT_UPDATE, DEEP_REWRITE, MERGE ou NOINDEX. En mode PUBLISH_REVIEW, remplace l'ancien brand-editorial-publish-gate.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 15–15

~~~~text
Il ne réécrit pas la page par défaut. Il orchestre des skills spécialisés déjà présents dans le dépôt et ajoute uniquement les contrôles qui sont propres au cluster marques de bloc-notes-numeriques.fr.
~~~~

## `.agents/skills/brand-content-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique de rédaction et de refonte des pages /marques/ de bloc-notes-numeriques.fr. Orchestre majoritairement des skills GitHub existants pour produire un contenu d'affiliation e-commerce utile, sourcé, fact-checké, non templatisé et sans faux test. La structure éditoriale doit découler de l'intention et des preuves, jamais du seul type de page.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

## `.agents/skills/comparison-analysis-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique d'analyse des pages /comparatifs/ de bloc-notes-numeriques.fr. Orchestre principalement des skills GitHub externes pour l'intention, l'audit, les preuves, l'on-page et la qualité éditoriale, puis ajoute seulement les contrôles spécifiques à une comparaison. Décisions: KEEP, LIGHT_UPDATE, DEEP_REWRITE, MERGE ou NOINDEX. En PUBLISH_REVIEW, sert de gate final avant validation humaine.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 83–83

~~~~text
Utiliser pour les comparatifs où le contexte change réellement la décision : étudiant, professionnel, PDF, mobilité, budget d'usage, etc.
~~~~

Lignes 192–192

~~~~text
- différence éditoriale trop faible entre `meilleur`, `étudiant`, `professionnel`, `tablette E Ink`, etc.
~~~~

## `.agents/skills/comparison-content-workflow/README.md`

Lignes 15–15

~~~~text
> Applique `comparison-content-workflow` à `/comparatifs/meilleur-bloc-notes-numerique/`.
~~~~

## `.agents/skills/comparison-content-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique de création et de réécriture des pages /comparatifs/ de bloc-notes-numeriques.fr. Orchestre principalement des skills GitHub externes pour l'intention, l'audit, la preuve, le brief, la rédaction, l'on-page et l'édition. La logique custom est limitée à la décision comparative et au contrôle du cluster.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 60–60

~~~~text
Pour les pages liées à un contexte réel (`étudiant`, `professionnel`, PDF, mobilité, etc.), traduire le besoin en contraintes et critères de décision.
~~~~

Lignes 232–232

~~~~text
- généralités applicables à n'importe quelle tablette E Ink.
~~~~

## `.agents/skills/content-and-copy/SKILL.md`

Lignes 7–7

~~~~text
  vendored_for: bloc-notes-numeriques.fr
~~~~

## `.agents/skills/content-audit/SKILL.md`

Lignes 3–3

~~~~text
description: Auditer une page éditoriale existante avant réécriture et décider KEEP, UPDATE, MERGE, REDIRECT ou REMOVE à partir de l'intention, de la valeur originale, des performances disponibles et des chevauchements. Adapté du skill content-audit de MarcW88/italiaanse-percolator.
~~~~

Lignes 7–7

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 10–10

~~~~text
# Content Audit — adaptation bloc-notes-numeriques.fr
~~~~

## `.agents/skills/content-brief-authoring/SKILL.md`

Lignes 7–7

~~~~text
  vendored_for: bloc-notes-numeriques.fr
~~~~

## `.agents/skills/deal-analysis-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique d'analyse des pages /bons-plans/ de bloc-notes-numeriques.fr. Audite une URL ou le cluster, contrôle intention, fraîcheur, preuve de prix, validité des offres, valeur affiliée, frontières éditoriales, industrialisation et SEO, puis décide KEEP, LIGHT_UPDATE, DEEP_REWRITE, MERGE ou NOINDEX. En PUBLISH_REVIEW, sert de gate final avant validation humaine et peut générer un handoff de correction vers deal-content-workflow.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

## `.agents/skills/deal-content-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique de création, correction et réécriture des pages /bons-plans/ de bloc-notes-numeriques.fr. Orchestre principalement des skills GitHub existants pour l'intention, la preuve de prix, la factualité, la valeur affiliée, le brief, la rédaction, l'on-page et l'édition. Il consomme les handoffs du deal-analysis-workflow et renvoie la page vers PUBLISH_REVIEW.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

## `.agents/skills/editorial-image-planner/SKILL.md`

Lignes 3–3

~~~~text
description: Décide si une page de bloc-notes-numeriques.fr a réellement besoin d'une image éditoriale générée, puis crée une requête compatible avec l'automatisation BFL. À utiliser après la rédaction et avant la publication.
~~~~

Lignes 6–6

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 58–58

~~~~text
- étudiant utilisant un appareil E Ink générique dans un contexte de cours ;
~~~~

## `.agents/skills/editorial-qa/SKILL.md`

Lignes 3–3

~~~~text
description: Laatste publicatiegate voor herstelde content op italiaanse-percolator.nl.
~~~~

Lignes 7–7

~~~~text
# Editorial QA — italiaanse-percolator.nl
~~~~

Lignes 69–69

~~~~text
Pour les contenus de `bloc-notes-numeriques.fr`, exécuter `.agents/skills/editorial-image-planner/SKILL.md` après la rédaction et avant la publication.
~~~~

## `.agents/skills/evidence-based-reviews/SKILL.md`

Lignes 3–3

~~~~text
description: Encadrer les reviews, avis et recommandations produit par des niveaux de preuve explicites sans inventer de test hands-on. Adapté du skill evidence-based-reviews de rampstackco/claude-skills et de sa réutilisation dans MarcW88/italiaanse-percolator.
~~~~

Lignes 7–7

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 10–10

~~~~text
# Evidence-Based Reviews — adaptation bloc-notes-numeriques.fr
~~~~

## `.agents/skills/guide-analysis-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique d'analyse des pages /guides/ de bloc-notes-numeriques.fr. Audite une URL ou le cluster, contrôle intention, rôle pédagogique, frontières avec usages/comparatifs/marques, preuves, fraîcheur, valeur affiliée, industrialisation éditoriale et SEO, puis décide KEEP, LIGHT_UPDATE, DEEP_REWRITE, MERGE ou NOINDEX. En mode PUBLISH_REVIEW, sert de gate final avant validation humaine.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 207–207

~~~~text
Exemple : annotation PDF comme procédure → Guide ; manière dont les PDF changent le workflow étudiant → Usage.
~~~~

## `.agents/skills/guide-content-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique de production et correction des guides SEO/GEO sous /guides/ de bloc-notes-numeriques.fr. Utiliser après guide-analysis-workflow lorsqu'une page existante nécessite LIGHT_UPDATE ou DEEP_REWRITE, ou pour créer un nouveau guide. Orchestre majoritairement des skills GitHub existants pour intention, recherche, preuves, brief, rédaction et QA.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 292–292

~~~~text
Lorsque la vraie question porte sur un contexte complet : étudiant, professionnel, réunion, dessin, remplacement du papier, lecture + notes, etc.
~~~~

## `.agents/skills/jobs-to-be-done/SKILL.md`

Lignes 8–8

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 23–23

~~~~text
Le job principal doit pouvoir être formulé sans mentionner « bloc-notes numérique », « tablette E Ink », une marque ou un modèle. Si la solution apparaît dans le job, le cadrage est trop produit-centric.
~~~~

Lignes 61–61

~~~~text
Le contenu doit traiter les freins autant que les bénéfices. Une page usage crédible explique donc aussi pourquoi quelqu'un pourrait rester avec du papier, un ordinateur, une tablette classique ou son système actuel.
~~~~

Lignes 67–76

~~~~text
- cahier papier ;
- ordinateur portable ;
- tablette LCD ;
- liseuse ;
- smartphone ;
- impression papier ;
- combinaison de plusieurs outils ;
- ne rien changer.

Ne pas limiter la comparaison aux appareils E Ink.
~~~~

Lignes 83–83

~~~~text
Une caractéristique peut aider à vendre l'appareil sans améliorer l'usage quotidien. Pour une page `/usages/`, privilégier les critères qui changent le Little Hire : friction d'import, vitesse pour retrouver une note, lisibilité réelle du PDF, simplicité d'export, poids porté tous les jours, etc.
~~~~

## `.agents/skills/seo-content-audit/SKILL.md`

Lignes 7–7

~~~~text
  vendored_for: bloc-notes-numeriques.fr
~~~~

Lignes 24–24

~~~~text
For bloc-notes-numeriques.fr, destructive actions are recommendations only unless the user explicitly asks to implement them.
~~~~

## `.agents/skills/seo-keyword/SKILL.md`

Lignes 9–9

~~~~text
  vendored_for: bloc-notes-numeriques.fr
~~~~

## `.agents/skills/seo-onpage/SKILL.md`

Lignes 7–7

~~~~text
  vendored_for: bloc-notes-numeriques.fr
~~~~

## `.agents/skills/site-design-review/SKILL.md`

Lignes 3–3

~~~~text
description: Auditer le design et l’implémentation frontend de bloc-notes-numeriques.fr afin de détecter les interfaces génériques ou manifestement générées par IA, les défauts UX, les problèmes de confiance éditoriale, d’accessibilité et de cohérence. Utiliser pour les audits de pages, composants, captures, previews et pull requests frontend. Ne pas utiliser pour les contenus SEO seuls ou le backend sans interface.
~~~~

Lignes 45–45

~~~~text
- La page évoque-t-elle un média éditorial consacré au papier numérique ?
~~~~

## `.agents/skills/site-design-review/references/playwright-visual-check.md`

Lignes 16–16

~~~~text
Les scopes disponibles sont :
~~~~

Lignes 42–43

~~~~text
  --route /guides/choisir-bloc-notes-numerique/ \
  --route /bons-plans/black-friday/
~~~~

Lignes 49–49

~~~~text
- `--base-url https://example.com` contrôle un déploiement existant sans lancer le serveur local ;
~~~~

## `.agents/skills/site-design-review/scripts/run-visual-review.mjs`

Lignes 5–5

~~~~text
import { mkdir, rm, writeFile } from 'node:fs/promises';
~~~~

Lignes 7–102

~~~~text

const BRAND_ROUTES = [
  '/marques/',
  '/marques/remarkable/',
  '/marques/remarkable/remarkable-paper-pro/',
  '/marques/remarkable/remarkable-paper-pro-avis/',
  '/marques/remarkable/remarkable-2/',
  '/marques/remarkable/remarkable-2-avis/',
  '/marques/remarkable/abonnement-connect/',
  '/marques/remarkable/accessoires/',
  '/marques/remarkable/alternatives/',
  '/marques/boox/',
  '/marques/boox/boox-note-air/',
  '/marques/boox/boox-tab-ultra/',
  '/marques/boox/avis/',
  '/marques/boox/accessoires/',
  '/marques/boox/alternatives/',
  '/marques/kindle-scribe/',
  '/marques/kobo-elipsa/',
  '/marques/supernote/'
];

const COMPARISON_ROUTES = [
  '/comparatifs/',
  '/comparatifs/meilleur-bloc-notes-numerique/',
  '/comparatifs/tablette-e-ink/',
  '/comparatifs/bloc-notes-numerique-professionnel/',
  '/comparatifs/bloc-notes-numerique-etudiant/',
  '/comparatifs/bloc-notes-numerique-couleur/',
  '/comparatifs/bloc-notes-numerique-a4/',
  '/comparatifs/bloc-notes-numerique-sans-abonnement/',
  '/comparatifs/bloc-notes-numerique-pas-cher/',
  '/comparatifs/kindle-scribe-vs-remarkable/',
  '/comparatifs/kindle-scribe-vs-kobo-elipsa/',
  '/comparatifs/remarkable-vs-boox/',
  '/comparatifs/remarkable-vs-supernote/',
  '/comparatifs/boox-vs-supernote/',
  '/comparatifs/kobo-elipsa-vs-remarkable/'
];

const USAGE_ROUTES = [
  '/usages/',
  '/usages/prise-de-notes-professionnelle/',
  '/usages/prise-de-notes-etudiant/',
  '/usages/prise-de-notes-reunion/',
  '/usages/lecture-et-prise-de-notes/',
  '/usages/dessin/',
  '/usages/remplacer-cahiers-papier/'
];

const GUIDE_ROUTES = [
  '/guides/',
  '/guides/choisir-bloc-notes-numerique/',
  '/guides/liseuse-ou-bloc-notes-numerique/',
  '/guides/tablette-classique-ou-tablette-e-ink/',
  '/guides/taille-ecran-bloc-notes-numerique/',
  '/guides/bloc-notes-numerique-couleur-ou-noir-et-blanc/',
  '/guides/bloc-notes-numerique-avec-ou-sans-abonnement/',
  '/guides/prix-bloc-notes-numerique/',
  '/guides/tablette-e-ink/',
  '/guides/encre-electronique-fonctionnement/',
  '/guides/latence-ecriture/',
  '/guides/ocr-manuscrit/',
  '/guides/autonomie-tablette-e-ink/',
  '/guides/formats-fichiers-compatibles/',
  '/guides/exporter-notes/',
  '/guides/synchroniser-notes-cloud/',
  '/guides/bloc-notes-numerique-google-drive/',
  '/guides/bloc-notes-numerique-onedrive/',
  '/guides/bloc-notes-numerique-dropbox/',
  '/guides/ecosysteme-ouvert-ou-ferme/',
  '/guides/annoter-pdf-tablette-e-ink/',
  '/guides/convertir-notes-manuscrites-en-texte/',
  '/guides/organiser-notes-numeriques/',
  '/guides/transfert-notes-vers-ordinateur/',
  '/guides/imprimer-notes-numeriques/'
];

const DEAL_ROUTES = [
  '/bons-plans/',
  '/bons-plans/bloc-notes-numerique/',
  '/bons-plans/remarkable/',
  '/bons-plans/kindle-scribe/',
  '/bons-plans/kobo-elipsa/',
  '/bons-plans/boox/',
  '/bons-plans/bloc-notes-numerique-occasion/',
  '/bons-plans/black-friday/'
];

const SCOPES = {
  brands: BRAND_ROUTES,
  comparisons: COMPARISON_ROUTES,
  usages: USAGE_ROUTES,
  guides: GUIDE_ROUTES,
  deals: DEAL_ROUTES
};
~~~~

Lignes 109–109

~~~~text
function parseArgs(argv) {
~~~~

Lignes 111–111

~~~~text
    baseUrl: '',
~~~~

Lignes 115–115

~~~~text
    scope: ''
~~~~

Lignes 130–131

~~~~text
  if (options.scope && !SCOPES[options.scope]) {
    throw new Error(`Scope inconnu : ${options.scope}. Scopes disponibles : ${Object.keys(SCOPES).join(', ')}`);
~~~~

Lignes 133–134

~~~~text
  if (!options.routes.length && options.scope) options.routes = SCOPES[options.scope];
  if (!options.routes.length) options.routes = ['/marques/'];
~~~~

Lignes 153–153

~~~~text
const options = parseArgs(process.argv.slice(2));
~~~~

Lignes 155–155

~~~~text
  console.log('Usage: run-visual-review.mjs [--scope brands|comparisons|usages|guides|deals] [--route /chemin/] [--base-url URL] [--output dossier] [--port 4173]');
~~~~

## `.agents/skills/usage-analysis-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique d'analyse des pages /usages/ de bloc-notes-numeriques.fr. Audite une page ou le cluster, vérifie JTBD, rôle éditorial, cannibalisation avec comparatifs/guides, preuves, valeur affiliée, AI-slop et SEO, puis décide KEEP, LIGHT_UPDATE, DEEP_REWRITE, MERGE ou NOINDEX. En mode PUBLISH_REVIEW, sert de gate final avant validation humaine.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 178–178

~~~~text
- alternatives raisonnables au bloc-notes E Ink ;
~~~~

Lignes 182–182

~~~~text
Une page n'est pas justifiée uniquement parce qu'un mot-clé combine `bloc-notes numérique + étudiant/professionnel/dessin/etc.`.
~~~~

Lignes 190–190

~~~~text
- absence de cas où le bloc-notes numérique est un mauvais choix.
~~~~

Lignes 212–213

~~~~text
- `/usages/prise-de-notes-etudiant/` vs `/comparatifs/bloc-notes-numerique-etudiant/` ;
- `/usages/prise-de-notes-professionnelle/` vs `/comparatifs/bloc-notes-numerique-professionnel/`.
~~~~

Lignes 221–221

~~~~text
- `/usages/annotation-pdf/` vs `/guides/annoter-pdf-tablette-e-ink/`.
~~~~

Lignes 360–360

~~~~text
- alternatives hors E Ink considérées lorsqu'elles sont pertinentes ;
~~~~

## `.agents/skills/usage-content-workflow/SKILL.md`

Lignes 3–3

~~~~text
description: Workflow unique de production et correction des pages SEO/GEO sous /usages/ de bloc-notes-numeriques.fr. Utiliser après usage-analysis-workflow lorsqu'une page nécessite LIGHT_UPDATE ou DEEP_REWRITE, ou pour produire une nouvelle page centrée sur un job-to-be-done. Ne pas utiliser pour classer des produits, expliquer principalement une technologie ou rédiger une page de marque.
~~~~

Lignes 5–5

~~~~text
  adapted_for: bloc-notes-numeriques.fr
~~~~

Lignes 166–166

~~~~text
Une famille peut être, lorsque le sujet le justifie : appareil minimaliste, plateforme ouverte, grand écran PDF, couleur, liseuse avec stylet, tablette LCD, papier ou workflow hybride.
~~~~

Lignes 266–266

~~~~text
Utiliser lorsqu'une sous-question mérite une explication autonome : fonctionnement E Ink, OCR, export, synchronisation, taille d'écran, prix, latence, annotation PDF procédurale, etc.
~~~~

Lignes 311–311

~~~~text
- aucune alternative hors E Ink n'est considérée alors qu'elle est plausible ;
~~~~
