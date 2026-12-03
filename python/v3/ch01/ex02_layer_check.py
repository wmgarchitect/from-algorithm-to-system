"""Checking a drawing's layers, split into its three kinds."""

STANDARD = ["A-WALL", "A-DOOR", "A-GLAZ", "A-FURN", "A-ANNO"]


def read_layer_names(path):
    """Action: the answer depends on the file at this moment."""
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


def bad_layers(names, standard):
    """Calculation: names that are not in the standard."""
    allowed = set(standard)
    return [name for name in names if name not in allowed]


def note_text(drawing, bad):
    """Calculation: the note, decided before anything is sent."""
    if not bad:
        return f"{drawing}: layers OK"
    return f"{drawing}: rename {', '.join(bad)}"


def send_note(text):
    """Action: stands in for the e-mail to the drafter."""
    print("sent:", text)


names = read_layer_names("a-201-layers.txt")
send_note(note_text("A-201", bad_layers(names, STANDARD)))
