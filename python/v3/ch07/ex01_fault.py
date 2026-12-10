"""A take-off that is right in sequence and wrong when runs overlap."""

MODELS = {
    "block_a": [
        {"guid": "W-1", "vol": 2.4},
        {"guid": "", "vol": 1.1},
        {"guid": "", "vol": 0.7},
    ],
    "block_b": [{"guid": "S-1", "vol": 9.0}, {"guid": "", "vol": 3.2}],
}
summary = {"untagged": 0}
REPORTS = {}


def find_untagged(elements):
    return [e for e in elements if e["guid"] == ""]


def check_file(name):
    elements = MODELS[name]  # action: read a file
    found = find_untagged(elements)  # calculation
    summary["untagged"] += len(found)  # actions: read, then write
    REPORTS[name] = len(found)  # action: write a file


check_file("block_a")
check_file("block_b")
print(summary, REPORTS)
