# 056 – Evaluaties als beeswarm op Overzicht

**Status:** klaar <!-- idee | uitgewerkt | in bouw | klaar -->
**Laatst bijgewerkt:** 2026-12-08

## Doel

Als **coach** of **gildemeester** wil ik op Overzicht, onder de studententabel, een **beeswarm** zien: één bolletje per evaluatie op de tijdas, in de kleur van de groep vaardigheden (product, sociaal, persoonsvormend), zodat ik in één oogopslag zie wanneer mijn studenten evalueren en op welk soort vaardigheden.

Overgenomen uit pull request #15 van Morris (daar spec 056). Anders dan bij Morris **blijft** de staafgrafiek "Evaluaties per week" van [spec 029](../029-tijdlijn-evaluaties/spec.md) bestaan, als keuze op de pagina Evaluaties ([spec 065](../065-evaluaties-indelen/spec.md)).

## Gebruikers

- [x] Coach
- [x] Gildemeester
- Geen verschil.

## Betrokken begrippen

- Groepen vaardigheden (product, sociaal, persoonsvormend) en hun codes: [vaardigheden-openict.md](../../docs/vaardigheden-openict.md)
- Wat telt als evaluatie, behaald en openstaand: [voortgangsregels.md](../../docs/voortgangsregels.md); de telling van spec 029 F3, F3a blijft
- Kleuren: [design-system.md](../../docs/design-system.md)

## Functionele eisen

- [x] **F1 – Beeswarm op Overzicht.** De beeswarm staat op de pagina **Overzicht**, in een eigen kaart **onder de studententabel**. Hij gaat over dezelfde studenten als de tabel, na de filters van Overzicht (wie, semester, project, gilde, eigen keuzelijsten); een student die in twee groepen staat, telt één keer. Zoeken in de tabel verandert de grafiek niet. Een horizontale tijdas over de semesterperiode, **per dag**, met de weken als raster (verticale lijnen op maandag, eronder "W1" en de maandag, bijvoorbeeld "6/10"). Elke evaluatie (één vaardigheid in een verzoek, spec 029 F3) is één bolletje op de dag van indienen (spec 029 F3a). Bolletjes die elkaar zouden raken, schuiven verticaal uit elkaar, om een middenlijn heen.
  - *Acceptatie:* drie evaluaties op dezelfde dag staan als drie bolletjes boven elkaar op die dag; een evaluatie van een dag later staat iets rechts daarvan.
- [x] **F2 – Kleur per groep, alles vol.** Elk bolletje is gevuld in de LEF-kleur van de groep van zijn vaardigheid ([design-system.md](../../docs/design-system.md#vaardigheidscategorieën-uit-lef)): product, sociaal of persoonsvormend. De status (behaald, ingediend bij collega, ingediend bij mij) verandert het bolletje niet. Op één dag staan de groepen bij elkaar (product, sociaal, persoonsvormend). Onder de grafiek staat een legenda met de drie groepen.
  - *Acceptatie:* een behaalde OC en een openstaande OC zien er hetzelfde uit; een PL heeft de kleur van product.
- [x] **F3 – Vinkjes als filter.** De vinkjes van [spec 051](../051-weekgrafiek-vinkjes/spec.md) (behaald, ingediend bij collega, ingediend bij mij) staan ook onder de beeswarm, als filter: een soort zonder vinkje heeft geen bolletjes. Ze hebben hier geen kleurvakje, want de kleur is de groep. Het is dezelfde instelling als bij de staafgrafiek: een vinkje uitzetten op Overzicht zet het ook uit op Evaluaties en de studentpagina.
  - *Acceptatie:* zonder vinkje bij "behaald" staan alleen nog openstaande evaluaties in de grafiek.
- [x] **F4 – Hover en klik.** Bij hover (of focus) toont een bolletje: student, vaardigheid (code en naam), het niveau of "?", de datum van indienen, en bij behaald de datum van beoordelen en de beoordelaar, bij openstaand bij wie het is ingediend. Een klik opent de evaluatiepagina van dat verzoek ([spec 055](../055-evaluatie-invullen/spec.md)), met Overzicht als terugadres; een evaluatie zonder verzoek is niet klikbaar.
  - *Acceptatie:* een klik op het bolletje van "PL & BD 2e evaluatie" opent /evaluaties/<id> van dat verzoek.
- [x] **F5 – Lege toestand.** Zoals spec 029 F5 en spec 051 F3 ("Alle soorten staan uit…"). Zonder studenten op Overzicht staat er geen grafiek (de lege staat van spec 004).
- [x] **F6 – Eén student oplichten.** Ga je in de studententabel met de muis over de naam van een student (of staat de focus op die naam), dan worden alle bolletjes grijs behalve die van die student; die blijven in hun kleur en vallen extra op. Ga je eraf, dan is alles weer in kleur.
  - *Acceptatie:* hover over "Lotte de Vries" → alleen haar bolletjes zijn gekleurd, de rest is lichtgrijs; muis weg → alles weer gekleurd.
- [x] **F7 – Aan of uit.** De beeswarm is aan en uit te zetten in **Instellingen › Overzicht** en **Instellingen › Evaluaties** (één instelling; [spec 066](../066-overzicht-indelen/spec.md) F6, [spec 065](../065-evaluaties-indelen/spec.md)), standaard **uit** (gewijzigd 2026-12-08; eerst aan). Staat hij uit, dan staat er op Overzicht geen kaart. Staat de tabel uit, dan volgt hij de filters van Overzicht toch (spec 066, F4).
  - *Acceptatie:* beeswarm aan in Instellingen → Overzicht toont hem onder de tabel; uit → geen kaart.

### Buiten scope

- De staafgrafiek "Evaluaties per week" en de compacte voortgangstabel op Evaluaties (spec 029; aan of uit via spec 065).
- De weekgrafiek met blokjes op de studentpagina ([spec 032](../032-studentpagina/spec.md)); die blijft zoals hij is.

## Schermen

Geen eigen ontwerp; schets:

```
 W1 1/9   W2 8/9   W3 15/9  W4 22/9  W5 29/9
   │        │   ●    │        │  ●     │
   │  ●     │  ●●●   │   ●    │ ●●●    │
   │ ●●     │ ●●●●●  │  ●●    │●●●●●   │
 ──┴────────┴────────┴────────┴────────┴──
   ● product   ● sociaal   ● persoonsvormend
   ☑ behaald  ☑ ingediend bij collega  ☑ ingediend bij mij
```

## Data

- **Bron:** de lokale database, zoals spec 029; geen nieuwe Portflow-aanroepen.
- Geen grafiekbibliotheek: inline SVG ([architectuur.md](../../docs/architectuur.md)). De posities worden op de server berekend.

## Technische eisen

- De telling blijft op één plek (spec 029, `timeline.py`); de staven en de beeswarm gebruiken dezelfde evaluaties.
- Uitgangspunt is de code van Morris (`timeline.swarm`, `timeline._place`, `_swarm.html`), maar `timeline.week_counts` en de staven blijven bestaan.
- Tests met verzonnen namen.

## Open vragen

- [x] Waar? Op Overzicht onder de tabel, zoals de eindversie van Morris (gekozen 2026-12-08).
- [x] Vervangt hij de staafgrafiek? Nee; "Evaluaties per week" blijft een keuze op Evaluaties (spec 065).
- [x] Status? Alles vol, alleen de groep telt (F2); de vinkjes blijven als filter (F3).
- [x] Hover en klik? Tooltip, en een klik opent de evaluatie (F4).
- [x] Tijdas? Per dag (F1).
- [x] Aan of uit? Eigen keuze in Instellingen › Evaluaties, standaard aan (F7; gekozen 2026-12-08). Later dezelfde dag gewijzigd: ook in Instellingen › Overzicht, standaard uit (spec 066).

## Logboek

- 2026-12-06 – spec gemaakt en gebouwd door Morris in pull request #15 (eerst op Evaluaties, daarna naar Overzicht)
- 2026-12-08 – overgenomen in deze repository: op Overzicht, de staafgrafiek blijft, aan of uit via spec 065 (F7). Status uitgewerkt
- 2026-12-08 – F7 gewijzigd op verzoek van de gebruiker (spec 066): standaard uit, keuze ook in Instellingen › Overzicht
- 2026-12-08 – gebouwd op basis van de code van Morris (pull request #15); door de gebruiker bekeken en op klaar gezet. Status klaar
