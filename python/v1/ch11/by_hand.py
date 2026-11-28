"""By hand: predict every printed line before you run this."""


def as_numbers(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


versions = ["1.10.0", "1.9.5", "1.2.0"]
print("10.0" > "9.9", (10, 0) > (9, 9))
print(sorted(versions))
print(sorted(versions, key=as_numbers))
print(as_numbers("2.3.1") >= as_numbers("2.3"))
print(max(versions), max(versions, key=as_numbers))
