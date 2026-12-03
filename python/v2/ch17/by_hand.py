"""By hand: predict every line this script prints, then run it."""

from itertools import permutations

packs = {"p": {1, 2, 3}, "q": {3, 4}, "r": {4, 5}, "s": {1, 5}}
left, chosen = {1, 2, 3, 4, 5}, []
while left:
    best = max(sorted(packs), key=lambda k: len(packs[k] & left))
    chosen.append(best)
    left -= packs[best]
print(chosen)

bins: list[list[int]] = []
for w in [5, 4, 3, 3, 2, 2, 1]:
    for b in bins:
        if sum(b) + w <= 7:
            b.append(w)
            break
    else:
        bins.append([w])
print(bins, len(bins))
print(2**10, len(list(permutations("abcd"))))
