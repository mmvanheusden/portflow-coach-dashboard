# 062 – Vaardigheidsbadges in de LEF-kleur

**Status:** klaar <!-- idee | uitgewerkt | in bouw | klaar -->
**Laatst bijgewerkt:** 2026-12-08

## Doel

Als **coach** of **gildemeester** wil ik aan de kleur van een vaardigheidsbadge (OC, KO, PL, …) direct zien bij welke categorie hij hoort, zodat ik in een lijst met evaluaties snel zie of het om product-, sociale of persoonsvormende vaardigheden gaat.

Nu zijn alle badges lichtblauw.

## Gebruikers

- [x] Coach
- [x] Gildemeester
- Geen verschil.

## Betrokken begrippen

- Vaardigheden OC … RE en hun categorie: [vaardigheden-openict.md](../../docs/vaardigheden-openict.md); kleuren: [design-system.md](../../docs/design-system.md#vaardigheidscategorieën-uit-lef).

## Functionele eisen

- [x] **F1 – Kleur per categorie.** Elke vaardigheidsbadge krijgt een lichte achtergrond en donkere tekst in de LEF-kleur van zijn categorie: grijsblauw (product), saliegroen (sociaal), terracotta (persoonsvormend). Dat zijn dezelfde kleuren als die van de kolomkoppen van het studentenoverzicht.
  - *Acceptatie:* op Evaluaties is een OC-badge blauwig, een PL-badge groenig en een RE-badge oranjeachtig; de tekst is goed leesbaar.
- [x] **F2 – Overal.** Dit geldt voor alle badges in de app: de lijsten op Evaluaties, de evaluatiepagina, het AI-advies, de gesprekken en Instellingen (keuze van de gebruiker).
  - *Acceptatie:* in de app bestaat geen vaardigheidsbadge zonder categoriekleur meer.

### Buiten scope

- De niveaulabels in de tabellen.

## Schermen

Geen eigen ontwerp; badge-stijl zoals nu, alleen de kleur verandert.

## Data

- Geen Portflow-gegevens.

## Technische eisen

- Eén CSS-klasse per categorie op `.skill-code` (`cat-product`, `cat-social`, `cat-personal`), gevuld vanuit `CATEGORY` in `skills.py`.

## Open vragen

- [x] Alleen Evaluaties of overal? → **Overal.**

## Logboek

- 2026-12-07 – spec aangemaakt op verzoek van de gebruiker; vraag beantwoord (overal); status in bouw
- 2026-12-07 – gebouwd: klassen `skill-product`, `skill-social`, `skill-personal` op elke `.skill-code` in de app (de statische export had al een eigen categoriestreep en blijft ongewijzigd). Contrast tekst/achtergrond 6,3–7,0. Getest en met een screenshot bekeken; status klaar
- 2026-12-08 – overgenomen uit [pull request #17](https://github.com/petersnoek-hu/portflow-coach-dashboard/pull/17) van Morris (daar spec 066); hernummerd naar 062 en op main gebouwd
- 2026-12-08 – getest (1074 tests) en in de browser bekeken met een kopie van de echte database; wacht op controle door de gebruiker
- 2026-12-08 – door de gebruiker bekeken en goedgekeurd; status klaar
