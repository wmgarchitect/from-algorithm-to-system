"""By hand: predict every printed line before you run this."""


def describe(width):
    if width:
        return f"{width} mm"


def pick(value, default=900):
    return value or default


def tag(element, prefix="A-"):
    element["tag"] = prefix + element["id"]


door = {"id": "D7"}
print(describe(0))
print(describe(800))
print(pick(0), pick(None), pick(1200))
result = tag(door)
print(result, door["tag"])
print(bool([]), bool([[]]), bool(" "))
