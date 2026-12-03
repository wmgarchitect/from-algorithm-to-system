"""Add one, remove one, a thousand times, at the boundary."""


def simulate(shrink_at: float, rounds: int) -> tuple[int, int]:
    capacity, size, copies = 16, 16, 0
    for _ in range(rounds):
        if size == capacity:  # add one element
            copies += size
            capacity *= 2
        size += 1
        size -= 1  # remove one element
        if size <= capacity * shrink_at:
            copies += size
            capacity //= 2
    return copies, capacity


print("shrink at one half:   ", simulate(0.5, 1_000))
print("shrink at one quarter:", simulate(0.25, 1_000))
