"""An issue log of unknown size, filled, then worked through."""

from dynamic_array import DynamicArray

log = DynamicArray()
for n in range(1, 2001):  # elements of the model
    if n % 7 == 0:  # in this test, every 7th has an issue
        log.append(f"ISSUE-{n}")
print("after checking:", len(log), log.capacity(), log.copies)

for n in range(7, 7 * 270 + 1, 7):  # fix 270 issues
    log.remove(f"ISSUE-{n}")
print("after fixing:  ", len(log), log.capacity(), log.copies)

ready = DynamicArray(512)  # reserved in advance
for n in range(1, 2001):
    if n % 7 == 0:
        ready.append(f"ISSUE-{n}")
print("reserved:      ", len(ready), ready.capacity(), ready.copies)
