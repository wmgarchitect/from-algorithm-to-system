"""Binary search written recursively: half the problem each call."""


def search(
    values: list[int], target: int, low: int, high: int
) -> int | None:
    if low > high:  # base case: nothing left
        return None
    mid = (low + high) // 2
    if values[mid] == target:  # base case: found
        return mid
    if values[mid] < target:
        return search(values, target, mid + 1, high)
    return search(values, target, low, mid - 1)


doors = [104, 110, 205, 207, 301, 312, 404, 415, 502, 510, 601]
print(search(doors, 415, 0, len(doors) - 1))
print(search(doors, 300, 0, len(doors) - 1))
