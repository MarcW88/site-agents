# Versions d’origine des six skills

## `.agents/skills/fact-check/SKILL.md`

Lignes 1–71

~~~~text
---
name: fact-check
description: Verifieer product- en koffieclaims op italiaanse-percolator.nl in een aparte pass na de inhoudelijke rewrite.
license: MIT
---

# Fact check — italiaanse-percolator.nl

Deze pass staat los van schrijven. Een claim is niet betrouwbaar omdat hij plausibel klinkt.

## Claims die altijd gecontroleerd moeten worden

- materiaal (aluminium, RVS, coatings);
- inhoud/capaciteit en cup-aanduidingen;
- inductiecompatibiliteit;
- vaatwasserbestendigheid;
- warmtebronnen;
- afmetingen en gewicht;
- elektrische vermogens;
- veiligheidsfuncties;
- meegeleverde onderdelen;
- modelvarianten;
- garantie wanneer genoemd;
- historische merkclaims;
- vergelijkende claims zoals sneller, duurzamer, lichter of beter;
- prijzen en beschikbaarheid wanneer als actueel gepresenteerd.

## Bronnenhiërarchie

1. fabrikant / officiële handleiding;
2. officiële distributeur;
3. betrouwbare retailer voor actuele verkoopinformatie;
4. onafhankelijke tests of vakbronnen;
5. meerdere gebruikersbronnen voor ervaringspatronen.

Gebruik geen andere affiliatepagina als primaire bron voor een productspecificatie als een officiële bron beschikbaar is.

## Proces

1. Extraheer alle verifieerbare claims.
2. Label: hard fact / soft fact / vergelijking / ervaring / mening.
3. Zoek een externe bron voor elke belangrijke claim.
4. Geef status:
   - CONFIRMED
   - PARTIAL
   - UNVERIFIED
   - CONTRADICTED
   - OUTDATED
5. Corrigeer alleen op basis van bewijs.
6. Laat onzekerheid zichtbaar; vul gaten niet op met modelkennis.

## Belangrijke grens

Gebruikerservaring mag niet transformeren in eigen ervaring.

"Gebruikers melden dat..." kan gerechtvaardigd zijn na voldoende brononderzoek.
"Wij merkten dat..." is verboden zonder aantoonbare eigen test.

## Output

Maak een compact verificatielog:

| Claim | Status | Source | Action |
|---|---|---|---|

Eindig met:
- **Overall confidence**
- **Corrections required**
- **Claims to remove if unverifiable**

Pas daarna mag `natural-writing` draaien.
~~~~

## `.agents/skills/editorial-qa/SKILL.md`

Lignes 1–93

~~~~text
---
name: editorial-qa
description: Laatste publicatiegate voor herstelde content van de site in site-profile.md.
license: MIT
---

# Editorial QA

Gebruik als laatste stap. Deze skill schrijft de pagina niet opnieuw tenzij een kleine fout direct corrigeerbaar is.

## Gate 1 — Intent

PASS wanneer:
- pagina één duidelijke primaire intentie heeft;
- het antwoord of de beslissingshulp vroeg genoeg komt;
- secties die niets bijdragen verwijderd zijn.

## Gate 2 — Original affiliate value

PASS wanneer:
- content duidelijk meer biedt dan fabrikant/merchanttekst;
- aanbevelingen criteria en beperkingen bevatten;
- affiliate links niet de enige waarde zijn;
- er geen gefingeerde first-hand ervaring staat.

## Gate 3 — Factuality

PASS wanneer:
- belangrijke productspecificaties geverifieerd zijn;
- onzekere claims gekwalificeerd of verwijderd zijn;
- prijzen niet als duurzaam vaststaand worden gepresenteerd;
- vergelijkingen bewijsbaar of duidelijk als redactioneel oordeel gemarkeerd zijn.

## Gate 4 — Natural Dutch

PASS wanneer:
- tekst natuurlijk Nederlands leest;
- geen opvallende clusters generieke AI-formuleringen aanwezig zijn;
- zins- en alinearitme niet mechanisch is;
- producttaal niet overdreven promotioneel is;
- intro en conclusie informatie toevoegen.

## Gate 5 — SEO preservation

PASS wanneer:
- primaire intentie en onderwerp behouden zijn;
- title/H1/hoofdonderwerp coherent zijn;
- interne links logisch blijven;
- geen nieuwe cannibalisatie is ontstaan;
- relevante termen natuurlijk aanwezig zijn;
- er geen keyword stuffing is.

## Gate 6 — User usefulness

Stel de eindvraag:

**Zou deze pagina nog steeds nuttig zijn als alle affiliate links verdwenen?**

Zo nee: FAIL.

Controleer ook:
- Kan de lezer na deze pagina een betere keuze maken?
- Is duidelijk wanneer een ander product geschikter is?
- Zijn concrete details makkelijker te vinden dan vóór de rewrite?
- Is er echte informatie toegevoegd in plaats van alleen nieuwe formuleringen?

## Gate 7 — Décision d'image éditoriale

Pour les contenus du site défini dans `site-profile.md`, exécuter `.agents/skills/editorial-image-planner/SKILL.md` après la rédaction et avant la publication.

PASS lorsque l'une des deux décisions est explicitement prise :

- `NOT_NEEDED` : aucune image générée n'apporte assez de valeur à la page ;
- une requête est créée dans `.content/image-requests/` avec un statut cohérent (`PENDING` pour une illustration générique à faible risque, `BLOCKED` lorsqu'une vraie image est nécessaire).

Ne jamais créer une image IA uniquement pour remplir la page. Ne jamais utiliser une image générée comme preuve d'un test, comme photo fidèle d'un produit précis, comme capture d'interface ou comme représentation de marque.

## Eindoutput

### PASS
Geef:
- status PASS;
- 3 belangrijkste verbeteringen;
- resterende kleine risico's.

### FAIL
Geef:
- status FAIL;
- failing gates;
- concrete blockers;
- naar welke skill teruggekeerd moet worden.

Een FAIL mag niet automatisch in een volledige rewrite veranderen.
~~~~

## `.agents/skills/affiliate-value/SKILL.md`

Lignes 1–80

~~~~text
---
name: affiliate-value
description: Verhoog de originele beslissingswaarde van product-, review- en vergelijkingscontent op italiaanse-percolator.nl zonder fake hands-on ervaring.
license: MIT
---

# Affiliate value — italiaanse-percolator.nl

Gebruik voor productreviews, koopgidsen, categoriepagina's en vergelijkingen.

## Kernregel

De pagina moet nuttig blijven wanneer alle affiliate links worden verwijderd.

Een herschreven merchantbeschrijving is geen toegevoegde waarde.

## Evidence levels

Label informatie intern volgens deze niveaus:

### A — primaire productspecificatie
Officiële fabrikantdocumentatie, handleiding of productspecificatie.

### B — betrouwbare retailers / distributeurs
Gebruik voor beschikbaarheid of aanvullende specificaties, maar controleer tegen de fabrikant als bronnen botsen.

### C — gebruikerservaring
Patronen uit meerdere geloofwaardige gebruikersreviews of communities. Presenteer als ervaring van gebruikers, niet als eigen test.

### D — eigen test
Alleen gebruiken wanneer de gebruiker aantoonbare first-hand testdata, foto's, metingen of notities heeft aangeleverd.

Zonder D nooit schrijven: "we hebben getest", "in onze test", "wij merkten", "na weken gebruik".

## Verplichte beslissingswaarde

Bij een product of aanbeveling moeten waar relevant minstens deze vragen beantwoord worden:
- Voor wie is dit een goede keuze?
- Voor wie niet?
- Wat is het belangrijkste voordeel?
- Wat is de belangrijkste beperking?
- Welke alternatieven zijn logisch en waarom?
- Welke eigenschap verandert de aankoopbeslissing echt?
- Zijn er compatibiliteitsproblemen?
- Welke specs klinken belangrijk maar maken in de praktijk weinig verschil?

## Productvergelijkingen

Vergelijk producten op vooraf gekozen criteria. Kies criteria vóór de winnaar.

Voor mokapots/percolators kunnen relevante criteria zijn:
- warmtebron en inductiecompatibiliteit;
- materiaal;
- bruikbare capaciteit versus marketingmaat;
- onderhoud;
- onderdelen/rubbers/filters;
- ergonomie;
- snelheid en gebruiksgemak;
- prijsniveau;
- beschikbaarheid van vervangonderdelen.

Gebruik alleen criteria die relevant zijn voor de specifieke query.

## Affiliate-integriteit

- Rangschik een product niet hoger enkel omdat de commissie aantrekkelijker is.
- Verberg nadelen niet.
- Presenteer prijs als momentopname tenzij dynamische data beschikbaar is.
- Noem een product niet "beste" zonder expliciete criteria.
- Maak duidelijk wanneer een oordeel gebaseerd is op deskresearch in plaats van eigen test.

## Output

Geef vóór een rewrite:
1. **Unique value already present**
2. **Merchant-like content to remove**
3. **Missing decision information**
4. **Evidence needed**
5. **Claims that must be qualified**
6. **Recommended comparison criteria**
~~~~

## `.agents/skills/search-intent/SKILL.md`

Lignes 1–68

~~~~text
---
name: search-intent
description: Bewaak zoekintentie, paginafunctie en on-page SEO bij herstel van Nederlandse content op italiaanse-percolator.nl.
license: MIT
---

# Search intent — italiaanse-percolator.nl

## Doel

Een goede tekst die de verkeerde intentie bedient, is geen succesvolle herstelpagina.

## Bepaal eerst

Voor elke URL:
- primaire query of querygroep;
- intentie: informationeel, commercieel onderzoek, transactioneel of navigerend;
- paginatype dat daarbij hoort;
- belangrijkste vervolgvraag van de gebruiker.

Gebruik GSC/SERP-data wanneer beschikbaar. Raad de targetquery niet wanneer historische data beschikbaar kan zijn.

## Typische site-intenties

### Informationeel
Voorbeelden: hoe werkt een percolator, percolator schoonmaken, welke koffie voor mokapot.

Antwoord vroeg en praktisch. Productlinks zijn secundair.

### Commercieel onderzoek
Voorbeelden: beste percolator, Bialetti vs ..., percolator voor inductie.

Geef selectiecriteria, verschillen, beperkingen en aanbevelingen per use case.

### Product / model
De gebruiker wil weten of een specifiek model bij hem past. Focus op eigenschappen die de aankoopbeslissing veranderen, niet op een lang merkverhaal.

### Categorie / merk
Help oriënteren binnen het assortiment en leid logisch naar relevante subpagina's.

## On-page regels

- Titel en H1 moeten dezelfde hoofdintentie ondersteunen, niet noodzakelijk exact dezelfde woorden bevatten.
- Noem het hoofdonderwerp vroeg en natuurlijk.
- H2's moeten echte beslisvragen of deelonderwerpen vertegenwoordigen.
- Voeg geen headings toe enkel om keywordvarianten te plaatsen.
- Gebruik synoniemen alleen wanneer Nederlanders ze echt gebruiken.
- Behoud sterke interne links; voeg alleen links toe die de volgende logische stap helpen.
- Meta description is voor CTR, niet voor keyword stuffing.
- Geen verplichte woordenaantallen.

## Cannibalisatiecheck

Flag wanneer meerdere repo-pagina's dezelfde primaire intentie lijken te bedienen. Geef aan:
- welke URL waarschijnlijk primair moet zijn;
- wat de andere URL uniek zou moeten maken;
- of MERGE waarschijnlijk beter is.

## Output

1. **Primary intent**
2. **Primary query/topic**
3. **User decision/problem**
4. **Correct page type**
5. **Intent gaps**
6. **Sections that do not serve intent**
7. **Internal-link opportunities**
8. **Cannibalization risk**
~~~~

## `.agents/skills/content-refresh/SKILL.md`

Lignes 1–67

~~~~text
---
name: content-refresh
description: Bepaal hoe een geselecteerde UPDATE-pagina van italiaanse-percolator.nl inhoudelijk moet worden hersteld zonder onnodige volledige rewrite.
license: MIT
---

# Content refresh — italiaanse-percolator.nl

Gebruik alleen nadat `content-audit` de beslissing UPDATE heeft gegeven.

## Principe

Behoud wat goed is. Herstel het probleem, niet automatisch de hele tekst.

## Diagnose

Classificeer de belangrijkste oorzaak:

- **Intent drift:** de pagina beantwoordt niet meer wat de zoekopdracht vraagt.
- **Thin value:** correcte maar oppervlakkige informatie zonder echte beslissingswaarde.
- **Merchant duplication:** inhoud leunt te sterk op fabrikant- of winkelbeschrijvingen.
- **Outdated:** specs, beschikbaarheid, modellen, compatibiliteit of adviezen zijn verouderd.
- **Weak structure:** cruciale informatie staat te laat of verspreid.
- **Cannibalization:** overlap met een andere URL.
- **Generic prose:** veel tekst maar weinig concrete informatie.
- **Trust gap:** productclaims of aanbevelingen zijn onvoldoende onderbouwd.

## Refreshniveau

### Light edit
Voor kleine actualisaties, slechte passages of ontbrekende antwoorden. Behoud minstens 70% van bruikbare inhoud.

### Major revision
Voor een goede URL met structurele inhoudsgaten. Herbouw secties, maar behoud sterke passages, bewezen headings en relevante interne links.

### Full rewrite
Alleen wanneer de huidige tekst grotendeels duplicatief, generiek of verkeerd gericht is. De URL en zoekintentie blijven behouden tenzij expliciet anders besloten.

## Verplichte verbeteringen

Een herstelde pagina moet waar relevant duidelijk maken:
- wat het product/type precies is;
- voor wie het geschikt is;
- wanneer je beter een alternatief kiest;
- belangrijkste verschillen met relevante alternatieven;
- praktische beperkingen;
- compatibiliteit (bijv. inductie/gas/elektrisch) als dat relevant is;
- onderhoud en gebruik alleen wanneer dit voor de keuze helpt;
- welke claims uit primaire bronnen komen en welke uit gebruikerservaringen/synthese.

## Niet doen

- extra FAQ's toevoegen puur voor SEO;
- alle headings vervangen omdat een model dat "beter" vindt;
- elk keywordvariant forceren;
- bestaande concrete informatie vervangen door vage vloeiende tekst;
- oude rankingtekst verwijderen zonder reden.

## Output

Lever eerst een **refresh plan** met:
1. wat blijft;
2. wat wordt verwijderd;
3. wat wordt herschreven;
4. welke nieuwe informatie nodig is;
5. welke claims eerst onderzocht moeten worden;
6. aanbevolen refreshniveau.
~~~~

## `.agents/skills/natural-writing/SKILL.md`

Lignes 1–75

~~~~text
---
name: natural-writing
description: Verwijder onnatuurlijke AI-schrijfpatronen uit Nederlandse content van italiaanse-percolator.nl zonder feiten, zoekintentie of nuttige details te verliezen.
license: MIT
---

# Natural writing — Nederlands

Gebruik na inhoudelijke verbetering en fact-check. Dit is geen AI-detector en geen poging om detectietools te omzeilen. Het doel is betere redactie.

## Hoofdregel

Verander alleen passages die daadwerkelijk onnatuurlijk, generiek of repetitief zijn. Een concrete goede zin hoeft niet "menselijker" gemaakt te worden.

## Veelvoorkomende patronen op deze site

Flag en herstel waar relevant:
- intro's die alleen de titel opnieuw formuleren;
- "Of je nu ... of ..." openingen;
- "Het is belangrijk om te weten dat...";
- "In de wereld van...";
- "Niet alleen X, maar ook Y" wanneer het niets toevoegt;
- overdreven gebruik van "bovendien", "daarnaast", "echter", "kortom";
- elk onderdeel met exact dezelfde lengte en opbouw;
- drie voordelen gevolgd door drie nadelen puur om symmetrie te creëren;
- generieke superlatieven zoals uitstekend, indrukwekkend, veelzijdig zonder bewijs;
- zinnen die alles als "ideaal" of "perfect" presenteren;
- conclusies die de hele pagina nog eens samenvatten;
- opgeblazen formuleringen waar een concreet feit sterker is;
- overmatige vetgedrukte labels en bulletlists;
- repetitieve tegenstellingstructuren;
- onnatuurlijk enthousiaste producttaal.

## Nederlandse stijl

Voorkeur:
- concreet;
- nuchter;
- deskundig maar niet afstandelijk;
- direct antwoord op praktische vragen;
- normale variatie in zinslengte;
- vaktermen wanneer nuttig, gewone woorden wanneer mogelijk.

Vermijd geforceerde spreektaal. "Menselijk" betekent niet slordig, grappig of informeel.

## SEO-behoud

Tijdens deze pass:
- verwijder geen belangrijk producttype of relevante zoekterm enkel voor stijlvariatie;
- verander geen feitelijke claim zonder fact-check;
- verander headings alleen als ze onnatuurlijk of inhoudelijk slecht zijn;
- voeg geen nieuwe claims toe;
- behoud interne links en productnamen.

## Rewriteprocedure

1. Markeer problematische passages.
2. Bepaal waarom ze onnatuurlijk zijn.
3. Maak minimale gerichte edits.
4. Herlees op ritme en herhaling.
5. Controleer dat betekenis, bewijsniveau en zoekintentie gelijk zijn gebleven.

## Output

Bij audit:
- fragment;
- patroon;
- severity: high / medium / low;
- aanbevolen wijziging.

Bij rewrite:
- volledige herziene passage;
- korte wijzigingssamenvatting.

Geen score die beweert te bepalen of tekst door AI geschreven is.
~~~~

