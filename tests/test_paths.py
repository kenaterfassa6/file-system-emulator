
import unittest
from paths import normalize


class PathsTests(unittest.TestCase):
    def test_absolute(self):
        self.assertEqual(normalize("/", "/a/../b/./c"), "/b/c")

    def test_relative(self):
        self.assertEqual(normalize("/docs", "../img//x.png"), "/img/x.png")

    def test_root(self):
        self.assertEqual(normalize("/docs", "../../.."), "/")

    def test_trailing(self):
        self.assertEqual(normalize("/docs/old", "drafts/"), "/docs/old/drafts")

    def test_empty(self):
        with self.assertRaises(ValueError):
            normalize("/", "")
