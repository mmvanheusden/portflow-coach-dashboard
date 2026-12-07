"""Spec 003, F18 and F19: the login window comes to the front, and the texts say where to look."""

import os
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from dashboard import window_front
from dashboard.portflow_connection import window_hint
from dashboard.window_front import Window, chromium_pid, pick_new_window, raise_mac


class PickNewWindowTest(unittest.TestCase):   # F18, Windows
    def test_new_browser_window_with_title(self):
        windows = [Window(1, "Chrome_WidgetWin_1", True),        # the dashboard browser, there before
                   Window(2, "Chrome_WidgetWin_1", False),       # a hidden helper window without title
                   Window(3, "Notepad", True),
                   Window(4, "Chrome_WidgetWin_1", True)]        # the login window
        self.assertEqual(pick_new_window(frozenset({1}), windows), 4)

    def test_firefox_window(self):
        self.assertEqual(pick_new_window(frozenset(), [Window(7, "MozillaWindowClass", True)]), 7)

    def test_nothing_new(self):
        self.assertIsNone(pick_new_window(frozenset({1}), [Window(1, "Chrome_WidgetWin_1", True)]))

    def test_snapshot_is_empty_elsewhere(self):
        self.assertEqual(window_front.snapshot("Darwin"), frozenset())


class ChromiumPidTest(unittest.TestCase):   # F18, macOS: which process is the login window
    def test_reads_singleton_lock(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.symlink("laptop.local-12345", Path(tmp) / "SingletonLock")
            self.assertEqual(chromium_pid(Path(tmp)), 12345)

    def test_no_lock(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(chromium_pid(Path(tmp)))


class FakeOsascript:
    """Stands in for subprocess.run; `answers` lists (returncode, stdout, stderr) per call."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.calls = []

    def __call__(self, command, **kwargs):
        self.calls.append(command)
        code, out, err = self.answers.pop(0) if self.answers else (0, "true", "")
        return subprocess.CompletedProcess(command, code, out, err)


class RaiseMacTest(unittest.TestCase):   # F18, macOS
    def test_system_events(self):
        run = FakeOsascript((0, "", ""))
        self.assertTrue(raise_mac(lambda: 321, threading.Event(), run=run))
        self.assertEqual(len(run.calls), 1)
        self.assertIn("System Events", run.calls[0][-1])
        self.assertIn("unix id is 321", run.calls[0][-1])

    def test_without_permission_tries_appkit_once(self):
        run = FakeOsascript((1, "", "execution error: Not authorized to send Apple events (-1743)"),
                            (0, "true\n", ""))
        self.assertTrue(raise_mac(lambda: 321, threading.Event(), run=run))
        self.assertEqual(len(run.calls), 2)
        self.assertEqual(run.calls[1][:3], ["osascript", "-l", "JavaScript"])
        self.assertIn("runningApplicationWithProcessIdentifier(321)", run.calls[1][-1])

    def test_waits_until_system_events_knows_the_process(self):
        run = FakeOsascript((1, "", "Can’t get process 1 (-1728)"), (0, "", ""))
        with mock.patch.object(window_front, "POLL_S", 0.01):
            self.assertTrue(raise_mac(lambda: 321, threading.Event(), run=run))
        self.assertEqual(len(run.calls), 2)
        self.assertIn("System Events", run.calls[1][-1])

    def test_no_process_does_nothing(self):
        run = FakeOsascript()
        self.assertFalse(raise_mac(lambda: None, threading.Event(), run=run))
        self.assertEqual(run.calls, [])

    def test_stopped_does_nothing(self):
        stop = threading.Event()
        stop.set()
        run = FakeOsascript()
        self.assertFalse(raise_mac(lambda: 321, stop, run=run))
        self.assertEqual(run.calls, [])


class NeverRaisesTest(unittest.TestCase):   # F18: logging in goes on when it does not work
    def test_errors_are_swallowed(self):
        def broken():
            raise RuntimeError("boom")

        window_front._bring_forward(frozenset(), broken, threading.Event(), "Darwin")


class WindowHintTest(unittest.TestCase):   # F19
    def test_per_system(self):
        self.assertEqual(window_hint("Windows"), "Zie je het niet? Kijk in de taakbalk.")
        self.assertEqual(window_hint("Darwin"), "Zie je het niet? Kijk in het Dock.")


if __name__ == "__main__":
    unittest.main()
