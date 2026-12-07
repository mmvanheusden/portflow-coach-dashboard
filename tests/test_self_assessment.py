"""Tests for spec 059: the self-assessment apart from the evaluations. All names are invented."""

import unittest
from datetime import date

from dashboard import progress, timeline
from dashboard.skills import SKILLS

from tests.test_student_page import USER, StudentPageCase

PERIOD = (date(2026, 9, 1), date(2027, 1, 31))
CHOSEN = {"OC": "2", "KO": "2", "JKO": "2", "KPM": "1", "PL": "2", "BD": "1", "SW": "1", "FO": "1", "PH": "1", "RE": "1"}


class SelfAssessmentCase(StudentPageCase):
    def hand_in(self, rid=90, day="2026-12-01", given=None, assessed_on="2026-12-10", assessor=USER,
                title="Zelfassessment semester 3"):
        """A self-assessment of all ten skills; `given` the levels of the assessor, if assessed."""
        for skill in SKILLS:
            self.add(skill, "self", day, CHOSEN[skill], rid=rid, title=title,
                     status="scored" if given is not None else "submitted")
            if given is not None:
                self.add(skill, "assessed", assessed_on, given.get(skill, CHOSEN[skill]), rid=rid,
                         assessor=assessor, title=title)

    def self_assessment(self):
        conn = self.conn()
        try:
            return timeline.student_self_assessment(conn, 1, *PERIOD)
        finally:
            conn.close()


class TestNotCounted(SelfAssessmentCase):   # F1
    def test_cell_without_the_final_level(self):   # F1 acceptance
        self.add("OC", "assessed", "2026-10-01", "2", rid=1)
        self.add("OC", "assessed", "2026-11-01", "2", rid=2)
        self.hand_in(given={"OC": "2"})
        cell = self.row()["progress"].cells["OC"]
        self.assertEqual(cell.text, "2/2")
        self.assertEqual(self.row()["progress"].cells["PL"].count, 0)

    def test_not_in_the_week_chart_or_the_blocks(self):   # F1
        self.hand_in(given={})
        row = self.row()
        weeks = timeline.week_counts([row], *PERIOD)
        self.assertEqual(sum(w["achieved"] for w in weeks), 0)
        self.assertEqual(sum(len(w["achieved"]) for w in timeline.student_weeks(row, *PERIOD)), 0)

    def test_reason_comes_last(self):   # voortgangsregels: other reasons first
        row = {"kind": "assessed", "skill": "OC", "level": None, "date": "2026-12-10", "review_request_id": 90}
        self.assertEqual(progress.not_counted_reason(row, set(), *PERIOD, {90}), "zonder niveau")
        self.assertEqual(progress.not_counted_reason(dict(row, level="2"), set(), *PERIOD, {90}), "zelfassessment")
        self.assertIsNone(progress.not_counted_reason(dict(row, level="2"), set(), *PERIOD))

    def test_professional_tasks_do_not_make_a_self_assessment(self):   # open vraag 4
        rows = [{"skill": s, "review_request_id": 5} for s in SKILLS[:9]] + [{"skill": "SW-RE", "review_request_id": 5}]
        self.assertEqual(progress.full_assessment_requests(rows), set())
        self.assertEqual(progress.full_assessment_requests(rows + [{"skill": "RE", "review_request_id": 5}]), {5})

    def test_assessed_list_shows_one_line_without_not_counted(self):   # F2
        self.hand_in(given={})
        conn = self.conn()
        try:
            items = timeline.student_assessed_requests(conn, 1, *PERIOD)
        finally:
            conn.close()
        self.assertTrue(items[0]["full_assessment"])
        self.assertTrue(all(s["counts"] for s in items[0]["skills"]))


class TestAssessmentRow(SelfAssessmentCase):   # F3-F5
    def test_levels_of_student_and_assessor(self):   # F3 acceptance
        self.hand_in(given={"PL": "1"})
        a = self.self_assessment()
        self.assertEqual((a["skills"]["OC"]["self"], a["skills"]["OC"]["assessed"]), ("2", "2"))
        self.assertTrue(a["skills"]["PL"]["differs"])
        self.assertFalse(a["skills"]["OC"]["differs"])
        html = self.html()
        self.assertIn('class="assessment-row"', html)
        self.assertIn("2 → 1", html)
        self.assertIn("is-different", html)
        self.assertIn('href="/evaluaties/90', html)
        self.assertIn("ingediend 1-12-2026", html)

    def test_not_yet_assessed_shows_the_chosen_levels(self):   # F3
        self.hand_in()
        a = self.self_assessment()
        self.assertFalse(a["assessed"])
        self.assertEqual([a["skills"][c]["self"] for c in SKILLS], [CHOSEN[c] for c in SKILLS])
        self.assertNotIn("→", self.html().split('class="assessment-row"')[1].split("</tr>")[0])

    def test_none_yet(self):   # F4
        self.assertIsNone(self.self_assessment())
        self.assertIn("Nog geen zelfassessment ingeleverd", self.html())

    def test_newest_in_the_period(self):   # F5
        self.hand_in(rid=80, day="2026-06-20", given={}, assessed_on="2026-06-30")   # before the period
        self.assertIsNone(self.self_assessment())
        self.hand_in(rid=91, day="2026-12-01", given={"PL": "1"})
        self.hand_in(rid=92, day="2027-01-10", title="Herkansing")
        self.assertEqual(self.self_assessment()["request_id"], 92)

    def test_excluded_assessor_hidden(self):   # F5
        self.hand_in(given={"PL": "1"}, assessor="Oud Student")
        conn = self.conn()
        with conn:
            conn.execute("INSERT INTO excluded_assessors (name_key, name) VALUES ('oud student', 'Oud Student')")
        conn.close()
        self.assertFalse(self.self_assessment()["assessed"])

    def test_only_on_the_student_page(self):   # buiten scope
        self.hand_in()
        self.assertNotIn('class="assessment-row"', self.client.get("/evaluaties").get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
