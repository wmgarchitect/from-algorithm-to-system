"""Duplicate GlobalIds, found with two different containers."""


def dup_in_list(guids: list[str]) -> tuple[list[str], int]:
    steps = 0
    found = []
    for i in range(len(guids)):
        for j in range(i + 1, len(guids)):
            steps += 1
            if guids[i] == guids[j]:
                found.append(guids[i])
    return found, steps


def dup_with_set(guids: list[str]) -> tuple[list[str], int]:
    steps = 0
    seen: set[str] = set()
    found = []
    for g in guids:
        steps += 1
        if g in seen:
            found.append(g)
        else:
            seen.add(g)
    return found, steps


def make_model(count: int) -> list[str]:
    guids = [f"GUID-{n}" for n in range(count)]
    guids[-1] = "GUID-7"  # one duplicate
    return guids


for count in (300, 3_000):
    model = make_model(count)
    found_a, steps_a = dup_in_list(model)
    found_b, steps_b = dup_with_set(model)
    print(f"{count:>6} list: {found_a} {steps_a:>10,}")
    print(f"{count:>6} set:  {found_b} {steps_b:>10,}")
