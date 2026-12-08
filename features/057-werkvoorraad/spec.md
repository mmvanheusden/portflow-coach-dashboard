# 057 – Werkvoorraad: binnen, nagekeken en open

**Status:** klaar <!-- idee | uitgewerkt | in bouw | klaar -->
**Laatst bijgewerkt:** 2026-12-08

## Doel

Als **coach** of **gildemeester** wil ik per week zien hoeveel evaluatieverzoeken er bij mij binnenkomen, hoeveel ik er heb nagekeken en hoeveel er nog open staan, zodat ik zie of mijn werkvoorraad groeit of krimpt.

Overgenomen uit pull request #15 van Morris (daar spec 057). Wat er verder op de pagina Evaluaties staat, regelt [spec 065](../065-evaluaties-indelen/spec.md).

## Gebruikers

- [x] Coach
- [x] Gildemeester
- Geen verschil: het gaat over de verzoeken **aan de gebruiker** ([spec 030](../030-te-beoordelen/spec.md)).

## Betrokken begrippen

- Evaluatieverzoek, Te beoordelen: [begrippen.md](../../docs/begrippen.md), [spec 030](../030-te-beoordelen/spec.md)
- De semesterperiode en de weken: zoals spec 029 en de beeswarm ([spec 056](../056-beeswarm-evaluaties/spec.md))

## Functionele eisen

- [x] **F1 – Plaats.** Op de pagina **Evaluaties**, als eigen kaart met de titel "Mijn werkvoorraad", op de plek die [spec 065](../065-evaluaties-indelen/spec.md) aangeeft. Dezelfde weken als de staafgrafiek "Evaluaties per week". Aan of uit via Instellingen › Evaluaties, standaard **aan**.
- [x] **F2 – Wat telt.** Alleen evaluatieverzoeken **aan de gebruiker** (alle statussen), ongeacht de keuze "wie". Eén verzoek telt als **1**, hoeveel vaardigheden het ook heeft.
  - **Binnen:** het verzoek telt in de week waarin de student het indiende.
  - **Nagekeken:** een beoordeeld verzoek telt in de week waarin het beoordeeld is: de datum van de beoordeling bij dat verzoek. Is die datum niet bekend (bijvoorbeeld een student die niet in het dashboard staat, of een geweigerd verzoek), dan telt het niet als nagekeken.
  - **Open:** **per dag** het aantal verzoeken dat die dag al was ingediend en nog niet was beoordeeld. Een afgerond verzoek zonder bekende datum telt nooit als open. Vandaag is dat hetzelfde aantal als bij **Te beoordelen door mij**; na vandaag loopt de lijn niet door. Binnen en nagekeken blijven per week.
  - *Acceptatie:* 3 verzoeken ingediend in W4, waarvan 1 beoordeeld in W5: W4 binnen 3; W5 nagekeken 1. De zwarte lijn staat op 1, 2 en 3 op de dagen van indienen en zakt naar 2 op de dag van beoordelen.
- [x] **F3 – Grafiek.** Eén horizontale lijn als nullijn.
  - **Boven** de lijn een groen ingekleurd vlak: per week het aantal **binnen**.
  - **Onder** de lijn een rood ingekleurd vlak: per week het aantal **nagekeken** (naar beneden).
  - Een **zwarte lijn** boven de nullijn: het aantal **open**, per dag.
  - Links een paar getallen als schaal. Boven en onder hebben **dezelfde schaal** (één verzoek is boven even hoog als onder), maar elk deel is zo hoog als nodig: boven tot het hoogste van binnen en open, onder tot het hoogste nagekeken. De nullijn staat dus niet in het midden. Onder de grafiek een legenda: binnen, nagekeken, open.
  - *Acceptatie:* open piekt op 31, nagekeken op 9: het bovendeel is ruim drie keer zo hoog als het onderdeel.
- [x] **F4 – Hover.** Bij hover over een week staan de week met datums en de drie getallen ("W4, 21/9 – 27/9: 3 binnen, 0 nagekeken, 3 open"; open: aan het eind van die week, of vandaag).
- [x] **F5 – Leeg.** Zijn er geen verzoeken aan de gebruiker in de semesterperiode, dan staat er "Nog geen evaluatieverzoeken aan jou in deze semesterperiode." Is Te beoordelen nog nooit opgehaald, dan staat er "Klik op Verversen om je evaluatieverzoeken op te halen." (zoals spec 030).

### Buiten scope

- Verzoeken aan collega's en de keuze "wie".
- Wanneer je een verzoek weigerde (het dashboard weet dat niet).
- Welke andere blokken op Evaluaties staan (spec 065). *Morris haalde in zijn F6 de voortgangstabel, de staafgrafiek en Te beoordelen door collega weg; hier worden dat keuzes in Instellingen.*

## Schermen

Geen eigen ontwerp; schets:

```
     5 ┤            ╱‾‾‾‾╲___                ← zwart: open
       ┤   ▄▄▄    ▄██▄                       ← groen: binnen
     0 ┼───────────────────────────────────  nullijn
       ┤        ▀▀    ▀█▀                    ← rood: nagekeken
     5 ┤
        W1  W2  W3  W4  W5  W6 …
   ■ binnen  ■ nagekeken  — open
```

## Data

- **Bron:** de lokale database; geen nieuwe Portflow-aanroepen. Binnen: `received_requests.created_at`. Nagekeken: de datum van de beoordeling bij dat verzoek in `evaluations` (soort `assessed`, hetzelfde `review_request_id`), anders de algemene toelichting van een beoordelaar in `review_comments`.
- Inline SVG, geen grafiekbibliotheek ([architectuur.md](../../docs/architectuur.md)).
- **Privacy:** alleen aantallen.

## Technische eisen

- Uitgangspunt is de code van Morris (`workload.py`, `tests/test_workload.py`).
- De telling op één plek in de code, met tests (verzonnen namen).
- De kaart werkt bij via de live-updates van [spec 063](../063-live-bijwerken/spec.md), net als Te beoordelen.

## Open vragen

- [x] Welke verzoeken? Aan mij (F2).
- [x] Eenheid? Verzoeken (F2).
- [x] Periode? Binnen en nagekeken per week, open per dag (F2).
- [x] Plaats? Op Evaluaties, volgorde volgens spec 065 (F1; gekozen 2026-12-08).

## Logboek

- 2026-12-06 – spec gemaakt en gebouwd door Morris in pull request #15
- 2026-12-08 – overgenomen in deze repository; Morris' F6 (alleen werkvoorraad en Te beoordelen door mij op Evaluaties) vervangen door de keuzes van spec 065. Status uitgewerkt
- 2026-12-08 – gebouwd op basis van de code van Morris (pull request #15); door de gebruiker bekeken en op klaar gezet. Status klaar
