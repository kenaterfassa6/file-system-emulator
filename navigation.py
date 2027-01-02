
from paths import normalize


def cd(fs, path):
    target = normalize(fs.cwd, path)
    node = fs.resolve(target)

    if not node.is_dir:
        raise NotADirectoryError(f"not a directory: {path}")

    fs.cwd = target


def pwd(fs):
    return fs.cwd
