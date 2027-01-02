import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from filesystem import FileSystem


class TestFileSystem(unittest.TestCase):
    def setUp(self):
        self.fs = FileSystem()
        self.fs.mkdir("docs")
        self.fs.write("docs/a.txt", "hello")

    def test_mkdir_and_ls(self):
        self.fs.mkdir("/docs/sub")
        self.assertEqual(self.fs.ls("docs"), ["a.txt", "sub"])

    def test_parent_links(self):
        node = self.fs.resolve("docs/a.txt")
        self.assertIs(node.parent, self.fs.resolve("docs"))

    def test_resolve_parent(self):
        parent, name = self.fs.resolve_parent("docs/new.txt")
        self.assertIs(parent, self.fs.resolve("docs"))
        self.assertEqual(name, "new.txt")

    def test_touch_keeps_content(self):
        self.fs.touch("docs/a.txt")
        self.assertEqual(self.fs.cat("docs/a.txt"), "hello")

    def test_touch_new_file(self):
        self.fs.touch("empty.txt")
        self.assertEqual(self.fs.cat("empty.txt"), "")

    def test_write_overwrites(self):
        self.fs.write("docs/a.txt", "bye")
        self.assertEqual(self.fs.cat("docs/a.txt"), "bye")

    def test_ls_file(self):
        self.assertEqual(self.fs.ls("docs/a.txt"), ["a.txt"])

    def test_errors_do_not_change_tree(self):
        cases = [
            (FileExistsError, lambda: self.fs.mkdir("docs")),
            (FileNotFoundError, lambda: self.fs.mkdir("no/child")),
            (FileNotFoundError, lambda: self.fs.cat("missing")),
            (NotADirectoryError, lambda: self.fs.touch("docs/a.txt/b")),
            (IsADirectoryError, lambda: self.fs.cat("docs")),
            (IsADirectoryError, lambda: self.fs.write("docs", "x")),
            (ValueError, lambda: self.fs.mkdir("/")),
            (ValueError, lambda: self.fs.resolve("")),
        ]
        for error, action in cases:
            with self.assertRaises(error):
                action()
        self.assertEqual(self.fs.ls("/"), ["docs"])
        self.assertEqual(self.fs.ls("docs"), ["a.txt"])
        self.assertEqual(self.fs.cat("docs/a.txt"), "hello")


if __name__ == "__main__":
    unittest.main()