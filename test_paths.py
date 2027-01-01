import tempfile
import unittest
from pathlib import Path

from main import audit


class LocalPathTests(unittest.TestCase):
    def test_only_regular_files_satisfy_a_local_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "album"
            folder.mkdir()
            (folder / "track.ogg").touch()
            playlist = Path(tmp) / "list.m3u"
            playlist.write_text("#EXTM3U\nalbum\nalbum/track.ogg\n", encoding="utf-8")
            self.assertEqual(audit(playlist), (2, ["2: missing album"]))
