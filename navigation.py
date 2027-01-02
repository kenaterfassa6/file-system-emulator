
from paths import normalize


def cd(fs, path):
    target = normalize(fs.cwd, path)
    node = fs.resolve(target)

    if not node.is_dir:
        raise NotADirectoryError(f"not a directory: {path}")

    fs.cwd = target


def pwd(fs):
    return fs.cwd

def within(path, ancestor):
    return path == ancestor or path.startswith(
        ancestor.rstrip("/") + "/"
    )


def rm(fs, path):
    target = normalize(fs.cwd, path)
    parent, name = fs.resolve_parent(target)
    node = fs.resolve(target)

    if node.is_dir and node.children:
        raise OSError("Directory is not empty")

    if within(fs.cwd, target):
        raise ValueError("Cannot remove current directory")

    del parent.children[name]
