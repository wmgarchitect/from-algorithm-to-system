"""Reading the language: from large patterns down to small ones."""

from language import CHAPTER, SMALLER, completes, depth, larger

print(completes("ONION"))
print(larger("ADAPTER"), larger("FAKE"))
names = sorted(
    {p for kids in SMALLER.values() for p in kids} | set(SMALLER)
)
ordered = sorted(names, key=lambda p: (depth(p), p))
for number, p in enumerate(ordered, 1):
    if depth(p) == 0 or p in ("ADAPTER", "STRATEGY", "COMMAND"):
        where = CHAPTER.get(p, "")
        print(f"{number:>2}. {p:<20} depth {depth(p)}  {where}")
print(len(ordered), "patterns")
