"""Five questions against 11,429 element numbers: scan or halve."""

from ex03_steps import binary_steps


def plain_steps(values: list[int], target: int) -> int:
    steps = 0
    for v in values:
        steps += 1
        if v == target:
            break
    return steps


raw = list(range(150_000, 180_000, 7)) + list(
    range(100_000, 150_000, 7)
)
tags = sorted(raw)
print(len(tags), raw[0], tags[0])

asked = [100_007, 123_456, 179_995, 150_000, 99_999]
total_plain = total_binary = 0
for tag in asked:
    a, b = plain_steps(raw, tag), binary_steps(tags, tag)
    total_plain += a
    total_binary += b
    print(f"{tag:>7}: scan {a:>6,}, binary {b:>3}")
print(f"total:   scan {total_plain:>6,}, binary {total_binary:>3}")
