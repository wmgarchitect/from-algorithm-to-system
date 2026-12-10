"""One table of rules, one loop, any number of element kinds."""

from access_rules import CHECKS, at_least, problems

ELEMENTS = [
    {"id": "D-01", "kind": "door", "clear_width": 900},
    {"id": "D-02", "kind": "door", "clear_width": 800},
    {"id": "C-01", "kind": "corridor", "width": 1100},
    {
        "id": "R-01",
        "kind": "ramp",
        "rise": 450,
        "run": 4800,
        "width": 1500,
    },
    {
        "id": "R-02",
        "kind": "ramp",
        "rise": 600,
        "run": 6000,
        "width": 1200,
    },
    {"id": "WC-1", "kind": "wc", "turning": 1500},
    {"id": "S-01", "kind": "stair"},
]

for element_id, problem in problems(ELEMENTS, CHECKS):
    print(f"{element_id:<5} {problem}")

stricter = {**CHECKS, "door": [at_least("clear_width", 950)]}
print(
    len(problems(ELEMENTS, CHECKS)),
    "problems;",
    len(problems(ELEMENTS, stricter)),
    "with 950 mm doors",
)
