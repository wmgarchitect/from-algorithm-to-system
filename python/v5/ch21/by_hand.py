"""Predict every line before you run it."""

from handover import key

names = ["Fire 1000", "Single 900"]
print("fire 1000" in names, key("fire 1000") in [key(n) for n in names])
print(repr(key("  W-G5\t")), len("W-G5 "), "W-G5 " == "W-G5")
print(
    "Lobby, WC".split(","), [p.strip() for p in "Lobby, WC".split(",")]
)
print(sorted(["W-12", "W-G1", "D-02", "W-11"]))
print("28" + "12.5", float("28") + float("12.5"), "9" < "28")
