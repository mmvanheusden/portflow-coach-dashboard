"""Tests for spec 058, F12-F17: notes in the Overzicht, on the student page, in the export and the
setting that turns them on and off. All names are invented."""

import json
import zipfile
from datetime import datetime, timezone

from dashboard import create_app, notes
from dashboard.portflow_connection import State
from tests.test_notes import NotesCase
from tests.test_student_export import END, START, TODAY, TOKEN, ExportCase

IN_PERIOD = datetime(2026, 10, 5, 12, 0, tzinfo=timezone.utc)
BEFORE = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)


class TestOverview(NotesCase):
    def overview(self, **query):
        return self.client.get("/", query_string=dict({"groep": "squad"}, **query)).get_data(as_text=True)

    def test_pencil_per_student_before_the_eye(self):   # F12
        html = self.overview()
        row = html[html.index('data-student-id="10"'):]
        row = row[:row.index("</tr>")]
        self.assertIn('title="Notitie maken over Fenna Verzonnen"', row)
        self.assertIn('data-note-panel="/notities/paneel?over=student-10"', row)
        self.assertIn('href="/notities?over=student-10"', row)   # without JavaScript
        self.assertLess(row.index('class="col-note"'), row.index('class="col-hide"'))

    def test_pencil_also_for_a_student_of_another_coach(self):   # F12
        self.assertIn('title="Notitie maken over Sem Gefantaseerd"', self.overview(wie="alle"))

    def test_pencil_per_project_only_in_project_groups(self):   # F13
        html = self.overview()
        self.assertIn('href="/notities?over=project-1"', html)
        self.assertIn('class="icon-button note-pencil group-note"', html)
        self.assertNotIn("group-note", self.overview(groep="semester"))

    def test_the_page_opens_with_the_project_chosen_and_the_cursor_in_the_text(self):   # F13
        html = self.page(over="project-1")
        self.assertIn('<option value="project-1" selected>', html)
        self.assertIn('name="tekst" rows="5" autofocus', html)


class TestPanel(NotesCase):
    def test_panel_shows_the_subject_and_earlier_notes(self):   # F12
        self.add("student-10", "Eerder gesprek")
        html = self.client.get("/notities/paneel?over=student-10").get_data(as_text=True)
        self.assertIn("Over Fenna Verzonnen", html)
        self.assertIn('name="over" value="student-10"', html)
        self.assertIn("Eerder gesprek", html)
        self.assertIn('href="/notities?over=student-10">Naar Notities', html)
        self.assertIn("data-close-panel>Annuleren", html)

    def test_panel_without_notes(self):   # F12
        html = self.client.get("/notities/paneel?over=student-11").get_data(as_text=True)
        self.assertIn("Nog geen notities over Bram Bedacht.", html)

    def test_save_from_the_panel(self):   # F12
        response = self.client.post("/notities/paneel", data={"over": "student-10", "tekst": " Wil KPM eerder evalueren. "})
        self.assertEqual(response.status_code, 204)
        conn = self.conn()
        try:
            self.assertEqual([n["text"] for n in notes.about(conn, "student-10")], ["Wil KPM eerder evalueren."])
        finally:
            conn.close()

    def test_panel_without_text_stays_open(self):   # F12
        response = self.client.post("/notities/paneel", data={"over": "student-10", "tekst": "  "})
        self.assertEqual(response.status_code, 400)
        self.assertIn("Vul een tekst in.", response.get_data(as_text=True))

    def test_unknown_subject(self):
        self.assertEqual(self.client.get("/notities/paneel?over=student-99").status_code, 404)
        self.assertEqual(self.client.post("/notities/paneel", data={"over": "student-99", "tekst": "x"}).status_code, 404)


class TestStudentPage(NotesCase):
    def test_card_between_progress_and_open_evaluations(self):   # F14
        self.add("student-10", "Over Fenna zelf", when=datetime(2026, 12, 1, 9, 0, tzinfo=timezone.utc))
        self.add("student-10", "Nieuwer", when=datetime(2026, 12, 2, 9, 0, tzinfo=timezone.utc))
        self.add("project-1", "Over Condor")
        self.add("student-11", "Over een ander")
        html = self.client.get("/studenten/10").get_data(as_text=True)
        self.assertLess(html.index('id="student-progress-title"'), html.index('id="student-notes-title"'))
        self.assertLess(html.index('id="student-notes-title"'), html.index('id="student-open-title"'))
        card = html[html.index('id="student-notes"'):html.index('id="student-open-title"')]
        self.assertIn("Over Fenna Verzonnen", card)
        self.assertIn("Over project Condor (02)", card)
        self.assertLess(card.index("Nieuwer"), card.index("Over Fenna zelf"))
        self.assertIn("Over Condor", card)
        self.assertNotIn("Over een ander", card)
        self.assertIn('data-note-panel="/notities/paneel?over=student-10"', card)

    def test_without_project_and_without_notes(self):   # F14
        html = self.client.get("/studenten/11").get_data(as_text=True)
        card = html[html.index('id="student-notes"'):html.index('id="student-open-title"')]
        self.assertIn("Nog geen notities over Bram Bedacht.", card)
        self.assertNotIn("Over project", card)

    def test_card_alone_for_after_saving(self):   # F14
        self.add("student-10", "Net opgeslagen")
        html = self.client.get("/studenten/10/notities").get_data(as_text=True)
        self.assertTrue(html.lstrip().startswith("<section"))
        self.assertIn("Net opgeslagen", html)


class TestSetting(NotesCase):
    def switch(self, on: bool):
        return self.client.post("/instellingen/notities", data={"aan": "1"} if on else {})

    def test_on_by_default_with_summary(self):   # F16
        html = self.client.get("/instellingen").get_data(as_text=True)
        self.assertIn('id="notities"', html)
        section = html[html.index('id="notities"'):]
        self.assertIn('<span class="setting-summary">Aan</span>', section[:2000])
        self.assertRegex(section[:3000], r'name="aan" value="1" checked')

    def test_off_summary_counts_the_kept_notes(self):   # F16
        self.add("student-10", "a")
        self.add("project-1", "b")
        response = self.switch(False)
        self.assertIn("notities=ok", response.headers["Location"])
        html = self.client.get("/instellingen").get_data(as_text=True)
        self.assertIn('<span class="setting-summary">Uit · 2 notities bewaard</span>', html)

    def test_off_everything_is_gone_and_back_when_on(self):   # F17
        self.add("student-10", "Bewaard tijdens uit")
        self.switch(False)
        overview = self.client.get("/?groep=squad").get_data(as_text=True)
        self.assertNotIn('href="/notities"', overview)            # menu
        self.assertNotIn("note-pencil", overview)                  # pencils
        self.assertNotIn('class="col-note"', overview)
        self.assertNotIn('id="student-notes"', self.client.get("/studenten/10").get_data(as_text=True))
        page = self.page(over="student-10")
        self.assertIn("Notities staan uit.", page)
        self.assertIn('href="/instellingen#notities"', page)
        self.assertNotIn("Bewaard tijdens uit", page)
        self.assertEqual(self.client.get("/notities/paneel?over=student-10").status_code, 404)
        self.client.post("/notities", data={"over": "student-10", "tekst": "mag niet"})
        conn = self.conn()
        try:
            self.assertEqual(notes.count_all(conn), 1)   # kept, nothing added
        finally:
            conn.close()
        self.switch(True)
        self.assertIn("Bewaard tijdens uit", self.page(over="student-10"))
        self.assertIn('href="/notities"', self.client.get("/").get_data(as_text=True))


class TestExport(ExportCase):
    def setUp(self):
        super().setUp()
        with self.conn:
            self.conn.execute("INSERT INTO squads (id, number, name, full_name) VALUES (1, '02', 'Condor', '02 Condor')")
            self.conn.execute("UPDATE students SET squad_id = 1 WHERE id = 1")
        notes.add(self.conn, "student-1", "**Gesprek** over planning", now=IN_PERIOD)
        notes.add(self.conn, "student-1", "Van voor de periode", now=BEFORE)
        notes.add(self.conn, "project-1", "Standup Condor", now=IN_PERIOD)

    def export(self, take_notes: bool):
        message = self.exports.start(1, START, END, "semesterperiode", today=TODAY, notes=take_notes)
        self.assertIsNone(message)
        path, _ = self.exports.file()
        self.zip = zipfile.ZipFile(path)
        self.addCleanup(self.zip.close)

    def test_notes_of_the_period_on_their_own_page(self):   # F15
        self.export(True)
        page = self.read("notities.html")
        self.assertIn("Over Anna van Appel", page)
        self.assertIn("<strong>Gesprek</strong> over planning", page)
        self.assertIn("Over project 02 Condor", page)
        self.assertIn("Standup Condor", page)
        self.assertNotIn("Van voor de periode", page)
        self.assertIn('href="notities.html"', self.read("index.html"))
        data = json.loads(self.read("gegevens.json"))
        self.assertEqual([n["tekst"] for n in data["notities"]["student"]], ["**Gesprek** over planning"])
        self.assertEqual(data["notities"]["project"]["naam"], "02 Condor")
        self.assertIn("\nnotities.html;", self.read("inhoud.csv"))

    def test_without_the_tick_no_notes(self):   # F15
        self.export(False)
        self.assertNotIn("notities.html", self.names())
        self.assertNotIn("notities", json.loads(self.read("gegevens.json")))
        self.assertNotIn("Gesprek", self.read("index.html"))


class TestExportPanel(ExportCase):
    def setUp(self):
        super().setUp()
        self.app = create_app(self.db_path)
        self.app.extensions["exports"] = self.exports
        self.app.extensions["portflow"]._token = TOKEN
        self.app.extensions["portflow"].state = State.CONNECTED
        self.client = self.app.test_client()
        self.fetch = {"X-Requested-With": "fetch"}

    def panel(self):
        return self.client.get("/studenten/1/exporteren", headers=self.fetch).get_data(as_text=True)

    def test_tick_with_the_count_of_the_period(self):   # F15
        notes.add(self.conn, "student-1", "In de periode", now=IN_PERIOD)
        notes.add(self.conn, "student-1", "Ervoor", now=BEFORE)
        html = self.panel()
        self.assertIn('name="notities" value="1" checked', html)
        self.assertIn("Notities meenemen (<span data-note-count>1</span>)", html)
        self.assertIn("De zip bevat ook jouw notities over de student en het project.", html)

    def test_no_tick_without_notes_in_the_period(self):   # F15
        notes.add(self.conn, "student-1", "Ervoor", now=BEFORE)
        html = self.panel()
        self.assertRegex(html, r'class="checkbox export-notes" data-note-days="[^"]*" hidden')

    def test_no_tick_when_notes_are_off(self):   # F17
        notes.add(self.conn, "student-1", "In de periode", now=IN_PERIOD)
        notes.set_enabled(self.conn, False)
        self.assertNotIn('name="notities"', self.panel())

    def test_tick_goes_along_with_the_start(self):   # F15
        notes.add(self.conn, "student-1", "In de periode", now=IN_PERIOD)
        self.client.post("/studenten/1/exporteren", headers=self.fetch,
                         data={"van": "2026-09-01", "tot": "2027-01-31", "notities": "1"})
        path, name = self.exports.file()
        with zipfile.ZipFile(path) as archive:
            self.assertIn(f"{name[:-4]}/notities.html", archive.namelist())
        self.client.post("/exporteren/opruimen")
        self.client.post("/studenten/1/exporteren", headers=self.fetch, data={"van": "2026-09-01", "tot": "2027-01-31"})
        path, name = self.exports.file()
        with zipfile.ZipFile(path) as archive:
            self.assertNotIn(f"{name[:-4]}/notities.html", archive.namelist())
