"""How many times must a facade strip be halved?"""


def halvings_bad(width: int, limit: int) -> int:
    return 1 + halvings_bad(width // 2, limit)  # never stops


def halvings(width: int, limit: int) -> int:
    if width <= limit:  # base case: answered directly
        return 0
    return 1 + halvings(width // 2, limit)  # recursive case


print(halvings(9600, 1500), halvings(1200, 1500))
try:
    halvings_bad(9600, 1500)
except RecursionError as error:
    print("RecursionError:", error)
