"""A direct-access table: when the key is already a small number."""

lengths = [None] * 501  # panels P-001 to P-500: one cell each
lengths[17] = 2400
lengths[230] = 1800


def length_of(name: str) -> int | None:
    return lengths[int(name[2:])]  # "P-017" -> 17 -> one step


print(length_of("P-017"), length_of("P-230"), length_of("P-499"))
