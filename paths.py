
def normalize(cwd, path):
    if path == "":
        raise ValueError("Empty path")

    stack = []

    if not path.startswith("/"):
        stack = cwd.strip("/").split("/") if cwd != "/" else []

    for part in path.split("/"):
        if part == "" or part == ".":
            continue

        if part == "..":
            if stack:
                stack.pop()
        else:
            stack.append(part)

    return "/" + "/".join(stack)
