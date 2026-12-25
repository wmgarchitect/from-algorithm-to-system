"""From a code to a cost section: the longest key wins."""

from classify import lookup, path
from sections import SECTIONS

codes = (
    "EF_25_30_25",
    "EF_25_30_97",
    "EF_25_10_40",
    "EF_25_55",
    "EF_30",
    "EF_250_10",
)
print(f"{'code':13}{'longest key':34}first key found")
for code in codes:
    first = next(
        (v for k, v in SECTIONS.items() if code.startswith(k)), None
    )
    print(
        f"{code:13}{str(lookup(SECTIONS, code)):34}"
        f"{first.split()[0] if first else None}"
    )
print(path("EF_250_10"))
