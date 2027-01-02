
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

def mv(fs, source, destination):
    src = normalize(fs.cwd, source)
    dst = normalize(fs.cwd, destination)

    old_parent, old_name = fs.resolve_parent(src)
    node = fs.resolve(src)

    if node.is_dir and within(dst, src):
        raise ValueError("Cannot move directory into itself")

    new_parent, new_name = fs.resolve_parent(dst)

    if new_name in new_parent.children:
        raise FileExistsError("Destination already exists")

    del old_parent.children[old_name]
    new_parent.children[new_name] = node

    node.name = new_name

    if within(fs.cwd, src):
        fs.cwd = dst + fs.cwd[len(src):]

