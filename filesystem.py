"""In-memory file system (Member 1: core tree and basic commands)."""


class Node:
    """One file or directory in the tree."""

    def __init__(self, name, is_dir, parent=None):
        self.name = name
        self.is_dir = is_dir
        self.parent = parent
        self.children = {}   # name -> Node (used by directories)
        self.content = ""    # text (used by files)


class FileSystem:
    """The whole tree, plus the current working directory."""

    def __init__(self):
        self.root = Node("/", True)
        self.cwd = "/"