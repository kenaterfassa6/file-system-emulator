"""In-memory file system (Member 1: core tree and basic commands)."""

from paths import normalize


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

    def resolve(self, path):
        """Return the Node at path, or raise an error."""
        if not path:
            raise ValueError("path cannot be empty")
        node = self.root
        for part in normalize(self.cwd, path).split("/"):
            if part == "":
                continue
            if not node.is_dir:
                raise NotADirectoryError(f"not a directory: {path}")
            if part not in node.children:
                raise FileNotFoundError(f"no such file or directory: {path}")
            node = node.children[part]
        return node

    def resolve_parent(self, path):
        """Return (parent directory Node, final name). The name may not exist yet."""
        if not path:
            raise ValueError("path cannot be empty")
        full = normalize(self.cwd, path)
        if full == "/":
            raise ValueError("operation not allowed on the root directory")
        parent_path, name = full.rsplit("/", 1)
        parent = self.resolve(parent_path or "/")
        if not parent.is_dir:
            raise NotADirectoryError(f"not a directory: {parent_path}")
        return parent, name

    def mkdir(self, path):
        """Create one directory. The parent must already exist."""
        parent, name = self.resolve_parent(path)
        if name in parent.children:
            raise FileExistsError(f"already exists: {path}")
        parent.children[name] = Node(name, True, parent)

    def touch(self, path):
        """Create an empty file. An existing entry is left unchanged."""
        parent, name = self.resolve_parent(path)
        if name not in parent.children:
            parent.children[name] = Node(name, False, parent)

    def write(self, path, content):
        """Replace a file's content, creating the file if needed."""
        parent, name = self.resolve_parent(path)
        node = parent.children.get(name)
        if node is not None and node.is_dir:
            raise IsADirectoryError(f"is a directory: {path}")
        if node is None:
            node = Node(name, False, parent)
            parent.children[name] = node
        node.content = content

    def cat(self, path):
        """Return a file's content."""
        node = self.resolve(path)
        if node.is_dir:
            raise IsADirectoryError(f"is a directory: {path}")
        return node.content

    def ls(self, path="."):
        """Return sorted names in a directory, or just the name of a file."""
        node = self.resolve(path)
        if not node.is_dir:
            return [node.name]
        return sorted(node.children)