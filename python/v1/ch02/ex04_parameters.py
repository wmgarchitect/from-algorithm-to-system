"""Positional, keyword, default and keyword-only parameters."""


def check_door(width, min_width=900, *, label="door"):
    """Return a message for a narrow door, or None."""
    if width < min_width:
        return f"{label}: {width} mm, needs {min_width} mm"
    return None


print(check_door(850))
print(check_door(850, 800))
print(check_door(width=950, min_width=1000))
print(check_door(850, label="D-104"))
try:
    check_door(850, 900, "D-104")
except TypeError as err:
    print("TypeError:", err)
