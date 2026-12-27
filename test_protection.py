import unittest
from generate_m3u import protect

HEADER = "#EXTM3U\n"
HD = '#EXTINF:-1 catchup-source="rtsp://example.invalid/test",Demo\nrtp://example.invalid/hd\n'
UHD = '#EXTINF:-1,Demo4K\nrtp://example.invalid/uhd\n'


class ProtectionTests(unittest.TestCase):
    def test_removal_and_return(self):
        old = HEADER + HD + UHD
        held, review = protect(old, HEADER + UHD)
        self.assertEqual(held, HEADER + UHD + HD)
        self.assertEqual(review["missing_channels"], ["Demo"])
        self.assertEqual(protect(held, HEADER + UHD), (held, review))
        self.assertEqual(protect(held, old), (old, dict(missing_channels=[], missing_replays=[])))

    def test_lost_replay(self):
        live = '#EXTINF:-1,Demo\nrtp://example.invalid/hd\n'
        held, review = protect(HEADER + HD, HEADER + live)
        self.assertEqual(held, HEADER + HD)
        self.assertEqual(review["missing_replays"], ["Demo"])

    def test_changed_source_does_not_inherit_replay(self):
        changed = UHD.replace("Demo4K", "Demo")
        held, review = protect(HEADER + HD, HEADER + changed)
        self.assertEqual(held, HEADER + changed + HD)
        self.assertEqual(review["missing_channels"], ["Demo"])

    def test_invalid_input(self):
        for text in (HEADER, "bad", HEADER + HD + HD):
            with self.assertRaises(ValueError):
                protect(HEADER + HD, text)
