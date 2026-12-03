"""A small sheet tool, used as input by ex06_find_actions.py."""

SCALES = (50, 100, 200)
settings = {"revision": "B"}
log = []


def scale_text(scale):
    return f"1:{scale}"


def revision():
    return settings["revision"]


def sheet_title(sheet, scale):
    return f"{sheet} {scale_text(scale)} rev {revision()}"


def checked(scale):
    return scale in SCALES


def note(message):
    log.append(message)


def save_titles(path, titles):
    with open(path, "w") as f:
        f.write("\n".join(titles))
