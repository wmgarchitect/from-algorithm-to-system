"""Binary search for door 415, printing the bounds at each look."""


def find_traced(values: list[int], target: int) -> int | None:
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        print(
            f"low {low:>2}  mid {mid:>2}  high {high:>2}"
            f"  value {values[mid]}"
        )
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return None


if __name__ == "__main__":
    doors = [104, 110, 205, 207, 301, 312, 404, 415, 502, 510, 601]
    print("found at", find_traced(doors, 415))
    print("found at", find_traced(doors, 300))
