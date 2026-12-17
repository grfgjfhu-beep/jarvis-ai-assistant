import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from jarvis import storage
from jarvis.commands import handle
from jarvis.music_loop import build_loop_command
from jarvis.youtube_helper import youtube_pack


class TestCommands(unittest.TestCase):
    def test_help_and_exit(self):
        reply, done = handle("help")
        self.assertIn("Commands", reply)
        self.assertFalse(done)
        _, done = handle("exit")
        self.assertTrue(done)

    def test_time(self):
        reply, _ = handle("time")
        self.assertIn("It is", reply)

    def test_open_site_uses_opener(self):
        opened = []
        reply, _ = handle("open youtube", opener=opened.append)
        self.assertEqual(opened, ["https://www.youtube.com"])
        self.assertIn("Opening", reply)

    def test_unknown(self):
        reply, _ = handle("blah blah")
        self.assertIn("help", reply)


class TestStorage(unittest.TestCase):
    def test_notes_and_reminders(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            storage.add_note("buy milk", path)
            self.assertEqual(storage.list_notes(path)[0]["text"], "buy milk")
            storage.add_reminder("21:00", "upload video", path)
            self.assertEqual(storage.list_reminders(path)[0]["time"], "21:00")


class TestHelpers(unittest.TestCase):
    def test_youtube_pack(self):
        pack = youtube_pack("rain sounds bamboo forest", hours=3)
        self.assertIn("3 Hours", pack["title"])
        self.assertIn("relaxation", pack["description"].lower())
        self.assertIn("sleep", pack["tags"])

    def test_loop_command(self):
        cmd = build_loop_command("music.mp3", 3, "out.mp4")
        self.assertEqual(cmd[0], "ffmpeg")
        self.assertIn("10800", cmd)


if __name__ == "__main__":
    unittest.main()
