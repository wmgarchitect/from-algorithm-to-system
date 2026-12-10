"""A fixed frame around a varying body: the body is passed in."""

from elements import MODEL


def no_storey(model):
    return [el["guid"] for el in model if el["storey"] is None]


def unrated_walls(model):
    return [
        el["guid"]
        for el in model
        if el["type"] == "Wall" and "FireRating" not in el["props"]
    ]


def run_section(title, check):
    print(f"== {title} ==")
    issues = check()  # the hole in the frame
    print(f"{len(issues)} issue(s) {issues}")
    return issues


run_section("No storey", lambda: no_storey(MODEL))
run_section("Unrated walls", lambda: unrated_walls(MODEL))
try:
    run_section("Passed too early", no_storey(MODEL))
except TypeError as error:
    print("TypeError:", error)
