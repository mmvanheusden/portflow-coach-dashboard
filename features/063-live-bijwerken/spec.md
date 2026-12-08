# 063 – Live bijwerken en automatisch verversen

**Status:** klaar <!-- idee | uitgewerkt | in bouw | klaar -->
**Laatst bijgewerkt:** 2026-12-08

## Doel

Als **coach** wil ik dat open tabbladen van het dashboard meteen bijwerken als er iets verandert (Portflow-status, ophaalronde, AI-advies, export, modeldownload, bijwerken van de app), zonder dat elk tabblad steeds zelf de server vraagt of er iets nieuws is. En ik wil dat het dashboard, als ik dat wil, zelf regelmatig ververst, zodat ik niet hoef te onthouden op Verversen te klikken.

Nu vraagt `app.js` op vijf plekken de server periodiek om de status (elke 1–60 s per tabblad). Dat is verspilling als er niets gebeurt, en traag (tot 60 s) als er wél iets gebeurt. Met Server-Sent Events (SSE) meldt de server zelf wanneer iets verandert.

Gebaseerd op het voorstel en de bouw van Morris in [pull request #16](https://github.com/petersnoek-hu/portflow-coach-dashboard/pull/16) (daar ook spec 063, "Live bijwerken zonder polling (SSE)"). De keuzes hieronder zijn opnieuw gemaakt door de gebruiker (2026-12-08).

## Gebruikers

- [ ] Coach
- [ ] Gildemeester
- Geen verschil: het gaat om de techniek achter het bijwerken en om één instelling.

## Betrokken begrippen

- Geen vaardigheden of niveaus. Verversen en ophaalronde: `docs/architectuur.md` › Verversen, [spec 005](../005-gegevens-ophalen/spec.md), [spec 041](../041-verversen-contextueel/spec.md), [spec 047](../047-sneller-verversen/spec.md).

## Huidige polling op main (inventarisatie 2026-12-08)

| Waar | Endpoint | Interval | Spec |
|---|---|---|---|
| Portflow-status en ophaalronde (elke pagina) | `GET /portflow/status` | 60 s; 2 s bij inloggen; 1,5 s tijdens ophalen | 003, 041 |
| Bijwerken van de app | `/versie` | 1,5–2 s | 020 (U3, U9) |
| AI-advies per kaart | `data-advice` | 3 s (ook na een fout) | 040 |
| Model downloaden (AI-instellingen) | `ai.pull_status` | 1 s; 3 s na een fout | 050 |
| Student exporteren | `/exporteren/status` | 1 s; 3 s na een fout | 054 |

## Functionele eisen

### Live bijwerken

- [x] **F1 – Eén verbinding per browser.** Alle tabbladen van het dashboard in één browser delen één SSE-verbinding naar de server. Dat werkt in Chrome, Edge, Firefox en Safari (vanaf 15.4). Kent een browser de benodigde techniek niet (`BroadcastChannel`), dan opent elk tabblad zijn eigen verbinding.
  - *Acceptatie:* gegeven 8 open tabbladen in één browser, dan staat er hooguit één verbinding naar `/events` open en laden pagina's in elk tabblad gewoon (een browser staat maar 6 verbindingen per server toe).
- [x] **F2 – Meteen bijwerken.** De server meldt zodra iets verandert: Portflow-status, een student in de ophaalronde is opgehaald, de ronde is klaar, een AI-advies is klaar, de voortgang van modeldownload, export en bijwerken van de app.
  - *Acceptatie:* gegeven een lopende ophaalronde, wanneer een student op het scherm is opgehaald, dan werkt dat tabblad binnen 1 s bij, zonder dat het tabblad zelf de server vraagt.
- [x] **F3 – De melding bevat de volledige stand.** Elke melding bevat de hele actuele stand van haar soort, geen verschil met de vorige:
  - `portflow`: wat `/portflow/status` nu teruggeeft (toestand, ophaalronde, opgehaalde studenten) en de HTML van statusknop, Verversen-knop, banner, naam in het gebruikersmenu en avatar ([spec 060](../060-gebruikersmenu-rechtsboven/spec.md));
  - `update`, `advice`, `pull`, `export`: wat hun statusendpoints nu teruggeven (voortgang, klaar, foutmelding; bij advies de HTML van de kaart).
  - De **inhoud van een pagina** (vaardigheidscellen, weekgrafiek, Te beoordelen, `data-live` uit spec 041 F7) stuurt de server niet mee, want die hangt af van de pagina en de filters van het tabblad. De melding `portflow` noemt welke studenten zijn opgehaald; een tabblad waarop zo'n student staat, haalt zijn `data-live`-onderdelen op zoals nu.
  - *Acceptatie:* tijdens een ophaalronde doet een tabblad geen verzoek naar `/portflow/status`; de voortgang op de knop loopt toch mee.
- [x] **F4 – Herstel na een onderbreking.** Valt de verbinding weg (app herstart, laptop uit de slaapstand, app even bevroren), dan herstelt hij vanzelf. Bij elke (her)verbinding stuurt de server eerst de actuele stand van elke soort. Een tabblad dat later bijkomt of weer zichtbaar wordt, krijgt meteen de laatst bekende stand.
  - *Acceptatie:* na het herstarten van de app is de status binnen 5 s weer actueel, zonder herladen.
  - *Acceptatie:* een AI-advies dat klaar komt terwijl de verbinding even weg is, staat na het herverbinden op het scherm, zonder herladen.
  - *Acceptatie:* een melding die nooit aankomt, geeft hooguit vertraging tot de volgende melding of het herverbinden, nooit een blijvend verkeerd scherm.
- [x] **F5 – Geen pollers meer.** De vijf pollers uit de tabel hierboven verdwijnen in één keer; er blijft geen lus over die de server periodiek om status vraagt. De bestaande statusendpoints blijven bestaan (voor tests en voor de pagina Bijwerken, F6).
- [x] **F6 – Bijwerken blijft werken.** De pagina "Bijwerken…" ([spec 020](../020-installatie/spec.md), U3 en U9) blijft werken terwijl de app zichzelf vervangt en dus even geen verbinding heeft, inclusief het blok "reageert al een paar minuten niet" en de handmatige installatieregels.
  - *Acceptatie:* een nagebootste mislukte update toont dezelfde meldingen en knoppen als nu.

### Automatisch verversen

Wijzigt [spec 005](../005-gegevens-ophalen/spec.md) F5 ("Alleen handmatig").

- [x] **F7 – Instelling.** In Instellingen › Portflow-koppeling staat een instelling **"Automatisch verversen"**: aan of uit, met een keuze hoe vaak: elke 30 minuten, elk uur, elke 2 uur of elke 4 uur. Standaard **aan**, **elk uur**.
  - *Acceptatie:* bij een nieuwe installatie staat de instelling aan op elk uur; uitzetten stopt de automatische rondes meteen.
- [x] **F8 – Wie.** Een automatische ronde is een gewone ronde (met de vingerafdruk van spec 047) voor de studenten die passen bij de **bewaarde filters van Overzicht** ([spec 023](../023-filters-onthouden/spec.md); zonder zoekterm), plus de lijsten die elke ronde volledig worden opgehaald (spec 041).
  - *Acceptatie:* filters op Overzicht "Mijn coachstudenten", token geldig, laatste ronde langer dan het interval geleden → er start een ronde voor precies die studenten.
- [x] **F9 – Wanneer.** Het interval telt vanaf de laatste ronde, handmatig of automatisch: vlak na een klik op Verversen komt er geen automatische ronde. Er start geen ronde als er al een loopt. **Niet bij het starten van de app en niet bij het ontwaken uit de slaapstand:** de eerste automatische ronde komt pas een interval later (spec 005 F5 blijft gelden voor het opstarten).
  - *Acceptatie:* de app start terwijl de laatste ronde drie uur geleden is → geen ronde bij het starten; een interval later wel.
- [x] **F10 – Nooit een inlogvenster.** Een automatische ronde start alleen met een geldig token en opent nooit een inlogvenster, ook niet om het token te verversen. Krijgt de ronde `401`, dan stopt hij stil en wacht hij op de gebruiker.
  - *Acceptatie:* token verlopen → geen ronde en geen venster; de status toont wat hij nu ook toont.
- [x] **F11 – Herkenbaar.** Na een automatische ronde toont de Verversen-knop hetzelfde als na een handmatige ("Bijgewerkt om … · N nieuw"); open tabbladen werken bij via F2. Achter "Bijgewerkt om … · N nieuw" staat dan "· automatisch" (de hele tekst staat bij hover, als de knop te smal is).

### Buiten scope

- WebSockets: niet nodig, verkeer van browser naar server gaat al via gewone POST-verzoeken.
- Meerdere gebruikers of verbinding via het netwerk: de app draait alleen op `127.0.0.1`.
- Embeddings (uit pull request #15): komen als soort `embeddings` mee zodra die functie is overgenomen.

## Schermen

Geen nieuw ontwerp. Alleen de instelling (F7) is nieuw: in de sectie **Portflow-koppeling** van Instellingen, als schakelaar met een keuzelijst.

## Data

- **Bron:** geen nieuwe Portflow-endpoints. Meldingen komen uit de bestaande achtergrondtaken (ophalen, Portflow-verbinding, AI-advies, modeldownload, export, bijwerken).
- **Verversen:** live (F1–F6); automatisch volgens F7–F11.
- **Privacy:** meldingen gaan alleen van de server op `127.0.0.1` naar de browser op dezelfde laptop. Ze bevatten dezelfde gegevens als de statusendpoints nu.

## Technische eisen

- SSE met een gewone Flask-streamingresponse (`text/event-stream`) op `/events`; **geen nieuwe dependency**.
- **Eén leidend tabblad** (F1), zoals Morris het bouwde: via `BroadcastChannel` kiezen de tabbladen een leider die de `EventSource` openhoudt en elke melding doorgeeft, met een hartslag elke 2 s; hoort een tabblad 6 s niets, dan neemt het over; bij twee leiders blijft het zichtbare tabblad (anders het laagste id); een sluitend tabblad meldt zich af (`pagehide`). Even twee leiders is onschadelijk door F3.
- Een SSE-verbinding houdt een thread van de Werkzeug-server bezet; met één verbinding per browser is dat geen probleem. Een hartslag (`: ping`) elke 15 s laat een dode verbinding opvallen.
- Basis voor de bouw: `dashboard/events.py`, `live` in `app.js` en `tests/test_events.py` uit pull request #16, zonder de delen voor embeddings, thema's en AI-overzicht (pull request #15).
- Beslissing vastleggen in `docs/architectuur.md` › Beslissingen; spec 005 F5 en spec 020 (U3, U9) bijwerken.

## Open vragen

- [x] Keuzes voor het interval (F7)? → **Elke 30 minuten, elk uur (standaard), elke 2 uur, elke 4 uur** (gekozen 2026-12-08).
- [x] Plek van de instelling (F7)? → **Instellingen › Portflow-koppeling** (gekozen 2026-12-08).
- [x] Automatisch verversen: in deze spec, als instelling, standaard aan (gekozen 2026-12-08).
- [x] Eén verbinding per browser of per tabblad? → **Per browser**, want `BroadcastChannel` werkt in Chrome, Edge, Firefox en Safari 15.4+; anders per tabblad (gekozen 2026-12-08).
- [x] Wat staat in een melding? → **De volledige stand** (gekozen 2026-12-08).
- [x] Welke pollers? → **Alle vijf in één keer** (gekozen 2026-12-08).
- [x] Welke studenten bij automatisch verversen? → **De bewaarde filters van Overzicht** (gekozen 2026-12-08).
- [x] Interval vast of instelbaar? → **Instelbaar** (gekozen 2026-12-08).
- [x] Een ronde bij het starten of ontwaken als het interval verstreken is? → **Nee** (gekozen 2026-12-08).

## Logboek

- 2026-12-08 – spec aangemaakt op basis van spec 063 uit pull request #16 van Morris; keuzes opnieuw gemaakt door de gebruiker (automatisch verversen als instelling, standaard aan en instelbaar; één verbinding per browser; volledige stand; alle pollers in één keer; filters van Overzicht; niet bij starten of ontwaken)
- 2026-12-08 – laatste vragen beantwoord (intervalkeuzes, plek in Instellingen › Portflow-koppeling); status uitgewerkt
- 2026-12-08 – gebouwd op basis van de code van Morris (pull request #16): `dashboard/events.py` (`/events`, momentopname, hartslag), `live` in `app.js` (leidend tabblad via `BroadcastChannel`) en de vijf pollers vervangen door `live.on(...)`; zonder embeddings. Automatisch verversen als instelling (`auto_refresh`, `auto_refresh_minutes`) in Instellingen › Portflow-koppeling; niet bij het starten (`booted_at`) en niet direct na de slaapstand (`note_check`: een pauze van meer dan 2 minuten tussen twee controles). Instellingen blijven bij Alles verwijderen. Tests in `tests/test_events.py` (21); de volledige suite slaagt
- 2026-12-08 – F11 verduidelijkt bij het bouwen: "Laatst ververst" in het statuspaneel gaat over het token, niet over de gegevens; daarom staat "· automatisch" op de Verversen-knop
- 2026-12-08 – getest in de browser met de nieuwste database: twee tabbladen delen één `/events`-verbinding, geen polling meer, een verversing in het ene tabblad verschijnt live in het andere ("Ophalen…", "Controleren… 0 van 18", "Bijgewerkt om 13:16 · 1 nieuw"), de instelling Automatisch verversen slaat op. F6 (Bijwerken) en F10 (nooit een inlogvenster) alleen met tests gecontroleerd; F1–F11 afgevinkt
- 2026-12-08 – door de gebruiker getest en goedgekeurd; status klaar
