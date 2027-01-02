
import unittest
from filesystem import FileSystem
from navigation import cd, pwd, rm, mv


class NavigationTests(unittest.TestCase):

    def setUp(self):
        self.fs = FileSystem()
        self.fs.mkdir("docs")
        self.fs.write("docs/notes.txt", "hello")

    def test_cd_and_pwd(self):
        cd(self.fs, "docs")
        self.assertEqual(pwd(self.fs), "/docs")

        cd(self.fs, "..")
        self.assertEqual(pwd(self.fs), "/")

    def test_invalid_cd(self):
        with self.assertRaises(FileNotFoundError):
            cd(self.fs, "missing")

        self.assertEqual(pwd(self.fs), "/")

    def test_rm_file(self):
        rm(self.fs, "docs/notes.txt")
        self.assertEqual(self.fs.ls("/docs"), [])

    def test_rm_empty_directory(self):
        self.fs.mkdir("empty")
        rm(self.fs, "empty")
        self.assertEqual(self.fs.ls("/"), ["docs"])

    def test_rm_nonempty_directory(self):
        with self.assertRaises(OSError):
            rm(self.fs, "docs")

        self.assertEqual(self.fs.ls("/docs"), ["notes.txt"])

    def test_mv_rename(self):
        mv(self.fs, "docs/notes.txt", "docs/report.txt")
        self.assertEqual(self.fs.ls("/docs"), ["report.txt"])

    def test_mv_file(self):
        mv(self.fs, "docs/notes.txt", "/notes.txt")
        self.assertEqual(self.fs.cat("/notes.txt"), "hello")
        self.assertEqual(self.fs.ls("/docs"), [])

    def test_mv_descendant(self):
        self.fs.mkdir("docs/sub")

        with self.assertRaises(ValueError):
            mv(self.fs, "docs", "docs/sub/new")

        self.assertEqual(self.fs.ls("/docs"), ["notes.txt", "sub"])

    def test_mv_existing_destination(self):
        self.fs.write("other.txt", "world")

        with self.assertRaises(FileExistsError):
            mv(self.fs, "docs/notes.txt", "other.txt")

        self.assertEqual(
            self.fs.cat("docs/notes.txt"), "hello"
        )
        self.assertEqual(self.fs.cat("other.txt"), "world")
