# 059 – Zelfassessment apart van de evaluaties

**Status:** klaar <!-- idee | uitgewerkt | in bouw | klaar -->
**Laatst bijgewerkt:** 2026-12-07

## Doel

Als **coach** wil ik dat het zelfassessment van een student niet als tien gewone evaluaties in de voortgangstabel staat, maar apart op de studentpagina, zodat de cellen alleen de evaluaties van het semester tonen en ik in één oogopslag zie welke niveaus de student zichzelf in het zelfassessment gaf.

Aanleiding: wie de semesterdata terugzet naar het vorige semester, ziet de beoordeling van het zelfassessment als extra niveau in elke cel (bijvoorbeeld `2/2/2` waar het `2/2` plus het eindniveau is).

## Gebruikers

- [x] Coach
- [x] Gildemeester
- Geen verschil.

## Betrokken begrippen

- Zelfassessment, eindassessment, semesteroordeel: [begrippen.md](../../docs/begrippen.md), [voortgangsregels.md](../../docs/voortgangsregels.md#assessment)
- Welke evaluaties tellen: [voortgangsregels.md](../../docs/voortgangsregels.md#welke-evaluaties-tellen)
- De compacte voortgangstabel op de studentpagina ([spec 032](../032-studentpagina/spec.md), F2; [spec 029](../029-tijdlijn-evaluaties/spec.md))

## Functionele eisen

- [x] **F1 – Zelfassessment telt nergens als evaluatie.** Een beoordeling die hoort bij een verzoek waarin de student alle tien vaardigheden indient (het zelfassessment, in de code `full_assessment`; beroepstaken tellen niet mee), telt niet als gewone evaluatie ([voortgangsregels.md](../../docs/voortgangsregels.md#welke-evaluaties-tellen)). Dus niet in:
  - de cellen van de voortgangstabel (Overzicht, Evaluaties, studentpagina);
  - "semester behaald" en het toetsprogramma (ook niet in de export, [spec 054](../054-student-exporteren/spec.md), F12);
  - de weekgrafiek op Evaluaties en de tijdlijn met blokjes op de studentpagina.
  - *Acceptatie:* een student met OC `2/2` uit twee gewone evaluaties en een beoordeeld zelfassessment met OC 2 toont in de cel `2/2`, niet `2/2/2`; de weekgrafiek telt in de week van het zelfassessment geen tien behaalde evaluaties.
- [x] **F2 – Wel in de export en bij Beoordeelde evaluaties.** Het zelfassessment blijft in de export staan (map `assessment/`, en per vaardigheid als "eindniveau"); daar staat bij de beoordelingen "telt niet mee: zelfassessment". Samen met de beoordeling door de coach is het zelfassessment daar de basis voor het oordeel of het semester is behaald. In "Beoordeelde evaluaties" op de studentpagina ([spec 032](../032-studentpagina/spec.md), F7) blijft het één regel "Assessment", zonder "telt niet mee".
- [x] **F3 – Rij "Assessment" op de studentpagina.** Onder de rij van de student in de compacte voortgangstabel staat een tweede rij met het label **"Assessment"** (een link naar de pagina van het verzoek, [spec 039](../039-evaluatie-voorbereiden/spec.md)) en de datum van indienen. Per vaardigheid het niveau dat de student koos, in een neutraal label (`0` … `4`, zoals bij Beoordeelde evaluaties). Is het zelfassessment beoordeeld, dan ook het niveau van de beoordelaar: `2 → 1`; wijkt dat af van wat de student koos, dan is het label rood omrand (zoals in de export). Zonder niveau: `–`. Bij hover: de naam van de vaardigheid, wat de student koos en wat de beoordelaar gaf, met naam.
  - *Acceptatie:* een student die in zijn zelfassessment OC 2 … RE 1 koos, waarvan de coach bij PL 1 gaf waar de student 2 koos, heeft onder zijn rij een rij "Assessment" met `2 → 2` … en bij PL een rood omrand `2 → 1`.
- [x] **F4 – Nog geen zelfassessment.** Is er in de semesterperiode geen zelfassessment, dan staat in de rij "Assessment" over de breedte van de vaardigheden: **"Nog geen zelfassessment ingeleverd"**.
- [x] **F5 – Welk zelfassessment.** Het zelfassessment dat in de semesterperiode is ingediend (datum van indienen). Bij een herkansing (twee zelfassessments) het nieuwste. Beoordelingen van een uitgesloten beoordelaar blijven verborgen.

### Buiten scope

- Het semesteroordeel (ON, BN, NN, NA) afleiden of tonen; dat staat in de export ([spec 054](../054-student-exporteren/spec.md), F10).
- Beroepstaken uit het zelfassessment.
- Een rij "Assessment" op Overzicht of Evaluaties (alleen op de studentpagina).
- "Assessment ingeleverd" bij een open zelfassessment blijft zoals het is.

## Schermen

Geen eigen ontwerp. De rij komt in de compacte voortgangstabel van de studentpagina, direct onder de rij van de student; het label "Assessment" staat in de kolom Student. Screenshot van de gebruiker (2026-12-07): de rij "Mert Altintas" met OC … RE.

## Data

- **Bron:** alleen de lokale database (tabel `evaluations`): de zelfevaluaties (`kind = 'self'`) met hun niveau, gegroepeerd per `review_request_id`. Geen nieuwe Portflow-aanroepen.
- **Privacy:** alleen voor de gebruiker, lokaal.

## Technische eisen

- De regel "telt niet als evaluatie" komt op één plek: in `progress.py` (`not_counted_reason`), met een eigen reden ("zelfassessment"), en een regel in [voortgangsregels.md](../../docs/voortgangsregels.md#welke-evaluaties-tellen).
- Herkenning van het zelfassessment op één plek (nu op vier plekken: `progress.py`, `timeline.py`, `requests_to_review.py`, `evaluation_page.py`).
- Tests voor F1–F4.

## Open vragen

- [x] **1. Reikwijdte van F1.** Beantwoord 2026-12-07: de niveaus uit het zelfassessment tellen nergens mee en zijn niet zichtbaar in de weekgrafiek en de blokjes; wel in de export, waar ze samen met de beoordeling door de coach de basis zijn voor het oordeel over het semester (F1, F2).
- [x] **2. Niveau van de student of ook van de beoordelaar?** Beantwoord 2026-12-07: allebei (F3).
- [x] **3. Welke periode?** Beantwoord 2026-12-07: ingediend in de semesterperiode, bij een herkansing het nieuwste (F5).
- [x] **4. "10 of meer vaardigheden".** Beantwoord 2026-12-07: alle tien vaardigheden in één verzoek; beroepstaken tellen niet mee.

## Logboek

- 2026-12-07 – spec aangemaakt op verzoek van de gebruiker, met open vragen
- 2026-12-07 – open vragen beantwoord door de gebruiker; status in bouw
- 2026-12-07 – gebouwd: `progress.full_assessment_requests` en een vijfde reden "zelfassessment" in `progress.not_counted_reason` (als laatste, zodat andere redenen voorgaan); de export zet de beoordelingen van een zelfassessment op "telt niet mee: zelfassessment" (`export_pages.py`); "Beoordeelde evaluaties" toont geen "telt niet mee" bij het zelfassessment; de rij "Assessment" uit `timeline.student_self_assessment` in `_compact_table.html` (alleen op de studentpagina). Regel vastgelegd in [voortgangsregels.md](../../docs/voortgangsregels.md#welke-evaluaties-tellen). Tests in `tests/test_self_assessment.py`; alle 1046 tests slagen. In de ontwikkelversie bekeken met demodata en een verzonnen zelfassessment. Status klaar
