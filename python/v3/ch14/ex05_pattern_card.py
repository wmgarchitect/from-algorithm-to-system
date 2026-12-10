"""A pattern in Alexander's form, kept as data, printed as a card."""

from textwrap import fill

from language import larger

UNITS = {
    "name": "UNITS AT THE EDGE",
    "context": "A core of logic is used from hosts that measure in "
    "different units: feet, millimetres, metres.",
    "problem": "If units are converted wherever a value is used, some "
    "place will forget, and the error is small enough to go unseen.",
    "forces": [
        "Each host insists on its own unit.",
        "Readers of the core should never wonder about a unit.",
        "Approximate factors look harmless and drift with size.",
    ],
    "therefore": "Give the core one unit, named in its docstrings. "
    "Convert in the faces only, with exact factors, and test the "
    "round trip through every face.",
    "smaller": ["exact factors", "a round-trip test per face"],
}


def card(p):
    lines = [p["name"], "", fill(p["context"], 64), ""]
    lines += [fill("* " + p["problem"], 64), ""]
    lines += [f"  - {force}" for force in p["forces"]]
    lines += ["", fill("Therefore: " + p["therefore"], 64), ""]
    lines.append("Completes: " + ", ".join(larger(p["name"])))
    lines.append("Completed by: " + ", ".join(p["smaller"]))
    return lines


for line in card(UNITS):
    print(line)
