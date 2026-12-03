"""Layers that break the office prefix rule."""

layers = ["A-WALL", "A-DOOR", "Layer1", "A-GLAZ", "walls"]


def bad_layers(names: list[str], prefix: str) -> list[str]:
    bad = []
    for name in names:
        if not name.startswith(prefix):
            bad.append(name)
    return bad


print(bad_layers(layers, "A-"))
