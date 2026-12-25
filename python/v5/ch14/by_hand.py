"""Predict every line before you run it."""

from diff import compare
from globalid import CHARS, compress, expand

print(expand("0000000000000000000000"))
print(compress("00000000-0000-0000-0000-000000000040"))
print(
    CHARS.index("$"),
    len(compress("ffffffff" * 4)),
    compress("f" * 32)[0],
)
old = {
    "a": {
        "attributes": 1,
        "properties": 1,
        "type": 1,
        "in": 1,
        "placement": 1,
        "classification": 1,
    }
}
new = {"a": dict(old["a"], placement=2, type=3), "b": dict(old["a"])}
r = compare(old, new)
print(r["added"], r["removed"], r["changed"], r["same"])
print(compare(new, old)["removed"], compare(old, old)["same"])
