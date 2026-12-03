"""Is a route through the flat a walk, a path, or neither?"""

from ex01_flat import flat


def check_route(route: list[str]) -> str:
    for a, b in zip(route, route[1:], strict=False):
        if not flat.has_edge(a, b):
            return f"no door between {a} and {b}"
    if len(set(route)) < len(route):
        return "a walk: it passes a room twice"
    return "a path"


for route in [
    ["Entry", "Hall", "Living", "Balcony"],
    ["Bed 2", "Bed 1", "Hall", "Kitchen", "Living", "Hall"],
    ["Bath", "Kitchen"],
]:
    print(" > ".join(route))
    print("   ", check_route(route))
