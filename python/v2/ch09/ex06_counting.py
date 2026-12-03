"""Counting sort: panel widths on a 50 mm module, no comparisons."""

widths = [1200, 600, 1500, 900, 1200, 450, 900, 1200, 600, 1500]
MODULE, LARGEST = 50, 3000

counts = [0] * (LARGEST // MODULE + 1)  # one counter per module
for w in widths:
    counts[w // MODULE] += 1

result = []
for slot, n in enumerate(counts):
    result.extend([slot * MODULE] * n)
print(result)
print(result == sorted(widths), len(counts), "counters")
