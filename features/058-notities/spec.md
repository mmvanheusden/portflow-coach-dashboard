# 058 – Notities

**Status:** klaar <!-- idee | uitgewerkt | in bouw | klaar -->
**Laatst bijgewerkt:** 2026-12-07

F1–F11 zijn gebouwd in PR #13 (branch `feature/notities`), F12–F17 daarna. Getest en goedgekeurd door de beheerder op 2026-12-07.

## Doel

Als **coach** of **gildemeester** wil ik snel een notitie kunnen maken over een student of een project (squad), bijvoorbeeld na een gesprek of standup. Ik wil die notities later per student of project kunnen teruglezen, ook op de plekken waar ik al met die student bezig ben: het Overzicht, de studentpagina en de export. Zo hoef ik dat niet los van het dashboard bij te houden.

Gevraagd (2026-12-04, PR #13):
- een tabblad **Notities** in het menu links, met een eigen pagina;
- bovenaan de pagina een invulvak, met rechtsboven een keuzelijst om de notitie aan een project of een student toe te voegen;
- notities krijgen automatisch een datum;
- op de pagina een keuzelijst waarmee je de notities leest.

Gevraagd door de beheerder (2026-12-07):
- in het Overzicht per student een pennetje, uiterst rechts vóór het oogje van Verbergen, om een notitie te maken;
- in het Overzicht per project een pennetje dat naar de pagina springt om voor dat project een notitie te maken;
- op de studentpagina een apart vak met de notities over de student en over zijn project, tussen Voortgang en Openstaande evaluaties;
- notities over de student en zijn project gaan mee in de export;
- bij Instellingen kun je notities aan- en uitzetten; standaard aan. Uit betekent: geen menu-item Notities en geen notities in de overzichten hierboven.

## Gebruikers

- [x] Coach
- [x] Gildemeester
- Bij **Over** op de pagina Notities staan alleen de studenten die jij coacht en hun projecten (F11). Via een pennetje of een link kun je ook een notitie maken over een andere student of een ander project. Wie alleen gildemeester is, coacht niemand; zie open vraag 9.

## Betrokken begrippen

- Squad (in de interface "project") en student: [begrippen.md](../../docs/begrippen.md), [gegevensmodel.md](../../docs/gegevensmodel.md#squad-project)
- Instellingen en hun indeling: [spec 053](../053-instellingen-ordenen/spec.md)
- Export van één student: [spec 054](../054-student-exporteren/spec.md)
- Studentpagina: [spec 032](../032-studentpagina/spec.md)

## Functionele eisen

### Pagina Notities (gebouwd in PR #13)

- [x] **F1 – Menu.** In het menu links staat **Notities**, als eigen item en niet onder Beheer, na Evaluaties. Het opent de pagina `/notities`. Alleen als notities aan staan (F16).
  - *Acceptatie:* het menu toont Notities na Evaluaties; klikken opent de pagina Notities, met Notities als actief item.
- [x] **F2 – Notitie maken.** Bovenaan de pagina staan:
  - een invulvak (meerdere regels);
  - rechtsboven een keuzelijst **Over** met jouw projecten en jouw studenten (F11), in twee groepen;
  - een knop **Opslaan**.

  Een notitie gaat over één student of één project (vraag 1). Opslaan zonder tekst of zonder keuze bij Over kan niet; de pagina zegt dan wat er ontbreekt en de getypte tekst blijft staan.
  - *Acceptatie:* je typt een tekst, kiest project "02 Condor" en slaat op. Dan staat de notitie bij Condor, met de datum van vandaag, en is het invulvak weer leeg.
- [x] **F3 – Automatisch gedateerd.** Een notitie krijgt bij het opslaan de datum en tijd. Die worden getoond als `4-12-2026 14:05`.
  - *Acceptatie:* een notitie die om 14:05 is opgeslagen toont `4-12-2026 14:05`. Je kunt de datum niet invullen.
- [x] **F4 – Notities lezen.** Er is één keuzelijst: **Over**, rechtsboven. Kies je daar een project of student, dan staan onder het invulvak meteen de notities erover, de nieuwste bovenaan, elk met datum en tekst. Zo zie je de eerdere notities terwijl je een nieuwe schrijft; wat je al typte blijft staan. Bij een project staan alleen de notities over dat project, niet die over de studenten erin (vraag 3). Na het opslaan blijft dezelfde keuze staan.
  - *Acceptatie:* gegeven twee notities over Condor en één over een student in Condor, wanneer je bij Over Condor kiest, dan zie je alleen de twee Condor-notities, de nieuwste bovenaan, en de getypte tekst blijft staan. Er is geen tweede keuzelijst.
- [x] **F5 – Leeg.** Is er nog niets gekozen, dan staat er "Kies een project of student om de notities te lezen." Zijn er geen notities over de keuze, dan staat er "Nog geen notities over …".
- [x] **F6 – Opmaak.** De tekst van een notitie wordt getoond als Markdown: kopjes, opsommingen, **vet**, *cursief* en `code`. Een enkele regelovergang blijft een regelovergang. HTML en scripts in de tekst worden niet uitgevoerd (vraag 6). Dit geldt overal waar een notitie staat: de pagina Notities, de studentpagina (F14) en de export (F15).
  - *Acceptatie:* een notitie met `- punt` en `**vet**` toont een opsomming en vette tekst; `<script>` staat er als gewone tekst.
- [x] **F7 – Aanpassen.** Bij elke notitie staat **Bewerken**. Dan wordt de tekst een invulvak met Opslaan en Annuleren. Een aangepaste notitie toont naast de datum "aangepast op 5-12-2026 09:10". Waarover de notitie gaat, verandert niet (vraag 2).
  - *Acceptatie:* je past een notitie van 4-12 aan op 5-12 om 09:10. Dan toont hij de nieuwe tekst, de datum 4-12-2026 en "aangepast op 5-12-2026 09:10".
- [x] **F8 – Verwijderen.** Bij elke notitie staat **Verwijderen**, met eerst een bevestiging, zoals bij projecten (vraag 2).
  - *Acceptatie:* na Verwijderen en bevestigen is de notitie weg; na Annuleren staat hij er nog.
- [x] **F9 – Mee verwijderen.** Wordt een project verwijderd, dan gaan de notities erover mee; de bevestiging noemt het aantal ("Ook de 3 notities over dit project worden verwijderd."). Hetzelfde geldt als een student verdwijnt, bijvoorbeeld de demo-studenten. "Alles verwijderen" ([spec 014](../014-alles-verwijderen/spec.md)) wist alle notities en noemt het aantal (vraag 4). Dit geldt ook als notities uit staan (F16).
  - *Acceptatie:* een project met 3 notities verwijderen toont "Ook de 3 notities over dit project worden verwijderd." in de bevestiging; daarna zijn die notities weg, en die over andere projecten niet.
- [x] **F10 – Namen verbergen.** Staat "Namen verbergen" aan ([spec 033](../033-namen-verbergen/spec.md))? Dan worden namen van studenten op deze pagina vervangen zoals op elke pagina, ook in de keuzelijsten en in de tekst van notities. Hetzelfde geldt voor de pennetjes (F12, F13) en het vak op de studentpagina (F14). De export toont de echte namen, zoals de rest van de export ([spec 054](../054-student-exporteren/spec.md), F1).
- [x] **F11 – Alleen jouw projecten en studenten.** In de keuzelijst Over staan alleen de studenten die jij als coach begeleidt, en hun projecten. Daar horen ook stagiairs zonder project bij.
  - "Jij" is de coach met je Portflow-naam, zoals bij "Maak mij coach" ([spec 021](../021-mezelf-toewijzen/spec.md)).
  - Een project heeft geen eigen coach: het is van jou als minstens één student erin jou als coach heeft ([begrippen.md](../../docs/begrippen.md): alle studenten in een squad hebben dezelfde coach).
  - Kies je via een link of pennetje (F12, F13) een ander project of een andere student, dan staat die bij Over en kun je er een notitie over maken en de notities lezen.
  - Begeleid je nog niemand, dan staat er een korte uitleg bij Over.
  - *Acceptatie:* gegeven Condor met een student van jou, een stagiair van jou zonder project, en Valk met alleen een student van een andere coach. Dan staan bij Over: Condor, de student in Condor en de stagiair; niet Valk en niet de student in Valk.

### Notities in het Overzicht (nieuw)

- [x] **F12 – Pennetje per student.** In het Overzicht ([spec 001](../001-studentenoverzicht/spec.md)) staat in elke studentrij uiterst rechts een pennetje, in een eigen smalle kolom direct vóór de kolom met het oogje van Verbergen ([spec 019](../019-eenvoudige-start/spec.md), F4). Het pennetje heeft de tooltip "Notitie maken over {naam}". Een klik opent rechts het **zijpaneel "Nieuwe notitie"** (vraag 8), zoals bij feedback, evaluaties en Exporteren:
  - bovenaan "Over {naam}", vast (geen keuzelijst);
  - het invulvak (Markdown mag, F6) met de cursor erin, en de knoppen **Opslaan** en **Annuleren**;
  - daaronder de notities over de student, de nieuwste bovenaan, met datum en tekst (F3, F6, F7), en een link "Naar Notities" die de pagina Notities opent met deze student gekozen. Zonder notities: "Nog geen notities over {naam}".

  Opslaan zonder tekst kan niet; het paneel zegt dat en blijft open. Na Opslaan sluit het paneel en blijf je op dezelfde plek in het Overzicht, met dezelfde filters. Annuleren, × of Escape sluit het zonder op te slaan, zoals elk zijpaneel. Bewerken en verwijderen gebeurt op de pagina Notities.
  - Het pennetje staat bij elke student in het Overzicht, ook bij studenten die je niet coacht (zie F11).
  - Of het pennetje laat zien dat er al notities zijn, hangt af van open vraag 10.
  - *Acceptatie:* in het Overzicht staat bij elke student een pennetje links van het oogje; met de muis erop staat "Notitie maken over Anna van Appel". Een klik opent het zijpaneel met "Over Anna van Appel" en haar eerdere notities; je typt, slaat op, het paneel sluit en je staat nog op dezelfde plek in het Overzicht. Op de pagina Notities staat de nieuwe notitie bij Anna.
- [x] **F13 – Pennetje per project.** Is het Overzicht gegroepeerd per project, dan staat in de kop van elke projectgroep een pennetje met de tooltip "Notitie maken over {project}". Een klik opent de pagina Notities met dat project bij Over gekozen, de notities erover eronder en de cursor in het invulvak. De groep "Zonder project" en groepen bij een andere groepering (semester, gilde, eigen kolom) hebben geen pennetje.
  - *Acceptatie:* in het Overzicht, gegroepeerd per project, klik je op het pennetje bij "02 Condor"; de pagina Notities opent met Condor bij Over en de eerdere Condor-notities eronder, en je kunt meteen typen.

### Notities op de studentpagina (nieuw)

- [x] **F14 – Vak Notities.** Op de studentpagina staat tussen **Voortgang** en **Openstaande evaluaties** een kaart **Notities** met twee delen:
  - **Over {student}:** de notities over deze student;
  - **Over project {project}:** de notities over het project van de student. Heeft de student geen project, dan ontbreekt dit deel.

  Per deel de nieuwste bovenaan, met datum, "aangepast op …" en tekst (F3, F6, F7). In de kop van de kaart staat een knop **Nieuwe notitie**, die hetzelfde zijpaneel opent als het pennetje (F12), over deze student. Na Opslaan sluit het paneel en staat de nieuwe notitie bovenaan bij "Over {student}". Bewerken en verwijderen gebeurt op de pagina Notities; elk deel heeft een link "Naar Notities" die daar opent met deze student of dit project gekozen. Zonder notities staat er "Nog geen notities over {student}" of "… over dit project". Hoeveel notities er staan, hangt af van open vraag 11.
  - *Acceptatie:* gegeven twee notities over Anna en één over haar project Condor, dan toont haar studentpagina tussen Voortgang en Openstaande evaluaties de kaart Notities, met de twee notities bij "Over Anna van Appel" en de ene bij "Over project 02 Condor".

### Notities in de export (nieuw)

- [x] **F15 – Export.** De export van één student ([spec 054](../054-student-exporteren/spec.md)) bevat de notities over de student en over zijn project, in dezelfde twee delen als F14:
  - een pagina `notities.html` in de map van de zip, met een link ernaar op `index.html`;
  - de notities ook in `gegevens.json` (tekst, datum van maken en van aanpassen, waarover) en de pagina in `inhoud.csv`;
  - de opmaak als Markdown, zonder JavaScript (spec 054, F28).

  Welke notities meegaan (vraag 12):
  - alleen notities die **in de gekozen periode zijn gemaakt** (spec 054, F7); de datum van aanmaken telt, niet die van aanpassen;
  - in het exportpaneel (spec 054, F1) staat een vinkje **"Notities meenemen (3)"**, met het aantal notities over de student en zijn project in de periode, standaard **aan**. Zijn er in de periode geen notities, dan staat het vinkje er niet en heeft de zip geen `notities.html`;
  - staat het vinkje aan, dan noemt de waarschuwing in het paneel ook: "De zip bevat ook jouw notities over de student en het project.";
  - staat het vinkje uit, dan gaan er geen notities mee: geen `notities.html` en niets in `gegevens.json`.

  Notities komen uit de eigen database van het dashboard, niet uit Portflow (zie *Technische eisen*).
  - *Acceptatie:* gegeven twee notities over Anna en één over Condor in de gekozen periode, en één over Anna van vóór de periode. Dan toont het paneel "Notities meenemen (3)", aangevinkt. Met het vinkje aan staat in haar zip `notities.html` met die drie notities in twee delen, gelinkt vanaf `index.html`, en staan ze in `gegevens.json`; de oudere notitie niet. Met het vinkje uit staat er geen enkele notitie in de zip.

### Aan- en uitzetten (nieuw)

- [x] **F16 – Instelling.** Bij Instellingen staat in de groep **Weergave** ([spec 053](../053-instellingen-ordenen/spec.md), F5) een sectie **Notities**, na Semesterperiode, met een schakelaar "Notities gebruiken" en een knop Opslaan. Standaard staat hij **aan**, ook in een bestaande database. Samenvatting in de dichte kop (spec 053, F4): "Aan" of "Uit · 12 notities bewaard" (met het echte aantal; "Uit" als er geen zijn).
  - *Acceptatie:* in een nieuwe database en in een bestaande database zonder deze instelling staat Notities aan; zet je hem uit en sla je op, dan toont de dichte kop "Uit · …".
- [x] **F17 – Uit is overal weg.** Staan notities uit, dan:
  - staat **Notities** niet in het menu (F1);
  - staan de pennetjes in het Overzicht er niet, ook niet de kolom ervoor (F12, F13);
  - staat de kaart Notities niet op de studentpagina (F14);
  - gaan er geen notities mee in de export (F15);
  - toont `/notities` alleen "Notities staan uit." met een link naar de sectie Notities bij Instellingen.

  De notities zelf blijven bewaard. Zet je notities weer aan, dan is alles terug. Alles verwijderen en het verwijderen van een project of student wissen ze ook als notities uit staan (F9).
  - *Acceptatie:* met drie notities over Anna zet je notities uit: het menu, het pennetje, de kaart op de studentpagina en `notities.html` in de export zijn weg. Zet je ze weer aan, dan staan de drie notities er weer.

### Buiten scope

- Notities over coaches of gildemeesters (vraag 1).
- Notities delen met collega's of naar Portflow sturen.
- Notities tonen in andere tabellen dan het Overzicht (bijvoorbeeld Beheer › Studenten of Evaluaties).
- "Alle notities" in één lijst en zoeken in notities (kan later).
- Notities aan- of uitzetten per student of project.

## Schermen

Geen afbeelding; schetsen in tekst. De pagina's gebruiken de bestaande kaarten, knoppen, keuzelijsten, het zijpaneel en de bevestiging uit [design-system.md](../../docs/design-system.md). Het pennetje is het pictogram `pencil`, dat ook bij Notities in het menu staat.

**Pagina Notities** (gebouwd):

```
Notities
┌───────────────────────────────────────────────┬──────────────────┐
│ Nieuwe notitie                                │ Over: [Condor ▾] │
│ ┌───────────────────────────────────────────┐ │                  │
│ │ (invulvak, Markdown mag)                  │ │                  │
│ └───────────────────────────────────────────┘ │       [Opslaan]  │
└───────────────────────────────────────────────┴──────────────────┘

┌───────────────────────────────────────────────────────────────────┐
│ 4-12-2026 14:05 · aangepast op 5-12-2026 09:10  [Bewerken] [Verw.] │
│ Standup: PO wil de demo verplaatsen naar volgende week.            │
└───────────────────────────────────────────────────────────────────┘
```

**Overzicht** (F12, F13), gegroepeerd per project:

```
┃ 02 Condor  Condor app voor …   4 studenten                      ✎ ┃   ← F13: pennetje in de groepskop
  Student            OC KO JKO KPM PL BD SW FO PH RE   Gilde  …   ✎  👁   ← F12: pennetje vóór het oogje
  Anna van Appel     1  1/2 …                                     ✎  👁
```

**Zijpaneel "Nieuwe notitie"** (F12, en de knop in F14), rechts over het Overzicht:

```
                                   ┌ Nieuwe notitie ─────────────── ✕ ┐
                                   │ Over Anna van Appel              │
                                   │ ┌──────────────────────────────┐ │
                                   │ │ (invulvak, Markdown mag)     │ │
                                   │ └──────────────────────────────┘ │
                                   │             [Annuleren] [Opslaan]│
                                   │ ──────────────────────────────── │
                                   │ Eerdere notities  Naar Notities ›│
                                   │ 5-12-2026 09:10                  │
                                   │ Gesprek over planning, …         │
                                   │ 1-12-2026 13:40                  │
                                   │ …                                │
                                   └──────────────────────────────────┘
```

**Studentpagina** (F14):

```
┌ Voortgang ───────────────────────────────────── [Bewerken] [Exporteren] ┐
└──────────────────────────────────────────────────────────────────────────┘
┌ Notities ──────────────────────────────────────────── [Nieuwe notitie] ┐
│ Over Anna van Appel                                    Naar Notities › │
│   5-12-2026 09:10  Gesprek over planning, wil KPM eerder evalueren.    │
│   1-12-2026 13:40  …                                                    │
│ Over project 02 Condor                                 Naar Notities › │
│   4-12-2026 14:05  Standup: PO wil de demo verplaatsen.                 │
└──────────────────────────────────────────────────────────────────────────┘
┌ Openstaande evaluaties · 2 ──────────────────────────────────────────────┐
```

**Instellingen**, groep Weergave (F16):

```
WEERGAVE
› Kleuren in de tabellen
› Semesterperiode
⌄ Notities
   [●] Notities gebruiken
       Notities over studenten en projecten, op de pagina Notities,
       in het Overzicht, op de studentpagina en in de export.
                                                          [Opslaan]
```

Gedrag dat niet uit de schetsen blijkt:
- Na opslaan in het zijpaneel sluit het paneel en blijf je waar je was: in het Overzicht op dezelfde plek met dezelfde filters, of op de studentpagina met de nieuwe notitie erbij (F12, F14).
- In het zijpaneel en op de studentpagina is een notitie niet te bewerken; daarvoor is de link naar Notities.

## Data

- **Bron:** het dashboard zelf. Er gaat niets naar Portflow en er komt niets uit Portflow.
- **Opslag:** een tabel `notes`, met per notitie:
  - id en tekst;
  - het moment van aanmaken en van de laatste aanpassing;
  - óf een student, óf een squad. De database dwingt af dat het er precies één is. Verdwijnt de student of squad, dan verdwijnt de notitie mee.
- **Instelling:** aan of uit in de tabel `settings` (F16); ontbreekt de waarde, dan staat het aan.
- **Privacy:** notities kunnen persoonlijke informatie over studenten bevatten. Ze blijven lokaal en gaan mee in reservekopieën (vraag 4). Met F15 gaan de notities uit de periode mee in de zip van de export, tenzij de gebruiker het vinkje uitzet; de waarschuwing in het exportpaneel (spec 054, F1) noemt dat. Vastleggen in [architectuur.md](../../docs/architectuur.md#privacy).

## Technische eisen

- Code in het Engels: `note`, `notes`; `squad` en `student` zoals in [begrippen.md](../../docs/begrippen.md#begrippen-in-de-code). Code in `dashboard/notes.py`.
- Markdown met `dashboard/markdown_text.py`. Geen nieuwe dependencies. Het commentaar in dat bestand en bij de filter `markdown` in `routes.py` verwijst naar specs die niet op main staan (release notes, AI-advies); aanpassen naar wat het hier doet.
- Of notities aan staan, wordt op één plek bepaald (bijvoorbeeld `notes.enabled(conn)`); menu, Overzicht, studentpagina, export en de routes van `/notities` gebruiken die.
- Export: de export werkt in een tijdelijke kopie van de database die vers uit Portflow wordt gevuld ([architectuur.md](../../docs/architectuur.md#privacy), spec 054). Notities staan niet in Portflow en moeten uit de eigen database komen.
- Het zijpaneel "Nieuwe notitie" (F12, F14) hergebruikt het bestaande zijpaneel (`_side_panel.html`) en slaat op via dezelfde code als de pagina Notities (`notes.add`). Zonder JavaScript gaat het pennetje naar de pagina Notities met de student gekozen (`/notities?over=student-12`).
- Tests voor F12–F17, waaronder: uit = geen menu-item, geen pennetjes, geen kaart, geen `notities.html` in de zip; aan/uit laat de notities in de database staan.

## Open vragen

- [x] **1. Persoon = student?** *Gekozen 2026-12-04:* een notitie gaat over een student of een project (projectgroep).
- [x] **2. Aanpassen en verwijderen.** *Gekozen 2026-12-04:* ja, met "aangepast op …".
- [x] **3. De leeskeuzelijst.** *Gekozen 2026-12-04:* bij een project alleen de notities over het project. "Alle notities" is niet gevraagd en staat buiten scope.
- [x] **4. Reservekopie en verwijderen.** *Gekozen 2026-12-04:* notities gaan mee in reservekopieën, en worden mee verwijderd met hun project of student.
- [x] **5. Elders tonen.** *Gekozen 2026-12-04:* nee, alleen op de pagina Notities. *Herzien 2026-12-07:* ook in het Overzicht (pennetjes), op de studentpagina en in de export (F12–F15).
- [x] **6. Opmaak.** *Gekozen 2026-12-04:* Markdown.
- [ ] **7. Twee soorten notities?** Bij Student bewerken staat al een veld **Notities** (`students.notes`, vrije tekst waar de Excel-import onbekende kolommen in zet; [gegevensmodel.md](../../docs/gegevensmodel.md)). Dat staat los van deze notities. Laten zoals het is, dat veld een andere naam geven (bijvoorbeeld "Opmerkingen"), of het tonen op de pagina Notities? Met F14 en F15 wordt het verschil zichtbaarder. Blokkeert het bouwen niet.
- [x] **8. Wat doet het pennetje bij een student (F12)?** Mogelijk waren: a. een zijpaneel "Nieuwe notitie"; b. een eigen pagina "Nieuwe notitie"; c. de pagina Notities met de student gekozen. *Gekozen 2026-12-07:* **a, het zijpaneel**, ook voor de knop Nieuwe notitie op de studentpagina (F14). Het pennetje bij een project (F13) blijft naar de pagina Notities gaan, zoals gevraagd.
- [ ] **9. Gildemeesters.** F11 vult Over alleen met studenten die je coacht. Iemand die alleen gildemeester is, ziet daar niets en kan alleen via een pennetje (F12) een notitie maken. Moeten bij Over ook de studenten van jouw gilde(s) staan? Blokkeert het bouwen niet.
- [ ] **10. Zichtbaar dat er notities zijn?** Moet het pennetje in het Overzicht laten zien dat er al notities over de student zijn (bijvoorbeeld een gevuld pennetje of een getal), of altijd hetzelfde? Blokkeert F12 niet: zonder antwoord is het altijd hetzelfde.
- [ ] **11. Hoeveel op de studentpagina?** Alle notities, of de laatste paar (bijvoorbeeld 5 per deel) met "Alle 12 notities ›" naar de pagina Notities? Blokkeert F14 niet: zonder antwoord staan ze er allemaal.
- [x] **12. Welke notities in de export?** De zip is een momentopname van één periode die kan worden ingeleverd (spec 054), en notities zijn de eigen aantekeningen van de coach. *Gekozen 2026-12-07:* alleen notities die in de gekozen periode zijn gemaakt, met een vinkje "Notities meenemen" in het exportpaneel dat standaard aan staat (F15).

## Logboek

- 2026-12-04 – spec aangemaakt op verzoek van de gebruiker, op branch `feature/notities` (vanaf main v0.21.0). Nummer 058, omdat 054–057 in gebruik zijn op `feature/ai-opmaak-en-embeddings`. Status idee
- 2026-12-04 – vragen 1–6 beantwoord; F7–F9 (aanpassen, verwijderen, mee verwijderen) en F6 (Markdown) toegevoegd. Status uitgewerkt
- 2026-12-04 – F11 toegevoegd op verzoek van de gebruiker: alleen projecten waarvan je coach bent. Open vraag 7 (het bestaande veld Notities bij een student) toegevoegd
- 2026-12-04 – F11 uitgebreid op verzoek van de gebruiker: ook alleen de studenten die je als coach begeleidt (in je projecten en stagiairs)
- 2026-12-04 – gebouwd: F1–F11 met tests (`tests/test_notes.py`); `dashboard/notes.py`, `templates/notes.html`, tabel `notes`; `markdown_text.py` overgenomen van spec 054. Een bestaande test zocht "Notities" op Student bewerken en vond nu het menu; aangepast. Nog niet in de browser bekeken
- 2026-12-04 – F4 aangepast op verzoek van de gebruiker: de keuzelijst Over bepaalt ook welke notities eronder staan; de tweede keuzelijst vervalt
- 2026-12-06 – ingediend als PR #13 door kaasbroodju
- 2026-12-07 – PR #13 getest door de beheerder met een kopie van de eigen database; alle tests slagen
- 2026-12-07 – uitgebreid op verzoek van de beheerder: F12–F13 (pennetjes in het Overzicht), F14 (kaart Notities op de studentpagina), F15 (export), F16–F17 (aan- en uitzetten bij Instellingen, standaard aan). F1, F6, F9, F10 en F11 daarop aangepast; Gebruikers rechtgezet (sprak F11 tegen). Open vragen 8–12 toegevoegd; vraag 5 herzien. Vragen 8 en 12 blokkeren F12 en F15
- 2026-12-07 – vraag 8 beantwoord door de beheerder: het pennetje bij een student en de knop op de studentpagina openen een zijpaneel "Nieuwe notitie". F12 en F14 uitgewerkt, schets van het paneel toegevoegd. Alleen vraag 12 (export) blokkeert nog
- 2026-12-07 – vraag 12 beantwoord door de beheerder: alleen notities uit de periode in de export, met een vinkje "Notities meenemen" dat standaard aan staat. F15 uitgewerkt. F12–F17 klaar om te bouwen; vragen 7, 9, 10 en 11 blokkeren niet
- 2026-12-07 – PR #13 overgenomen (merge in main, lokaal). F12–F17 gebouwd: pennetjes en zijpaneel (`_note_panel.html`, `/notities/paneel`), kaart op de studentpagina (`_student_notes.html`), `notities.html` en `notities` in `gegevens.json` van de export met het vinkje in het exportpaneel, sectie Notities bij Instellingen (`notes.enabled`). Tests in `tests/test_notes_places.py`; in de browser nagekeken met een kopie van de eigen database (Overzicht, zijpaneel, studentpagina, exportpaneel, aan/uit). F12 aangepast: het zijpaneel sluit met Annuleren, × of Escape, zoals de andere zijpanelen (niet met een klik ernaast)
- 2026-12-07 – door de beheerder getest en goedgekeurd, ook de export. Status klaar. Open vragen 7, 9, 10 en 11 blijven staan voor later
