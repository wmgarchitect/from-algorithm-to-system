"""The 22 characters of an IFC GlobalId are a 128-bit number
written in base 64, with an alphabet of IFC's own."""

CHARS = (
    "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_$"
)


def expand(global_id: str) -> str:
    """A GlobalId as the usual 36-character GUID."""
    n = 0
    for c in global_id:
        n = n * 64 + CHARS.index(c)
    h = f"{n:032x}"
    return f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"


def compress(guid: str) -> str:
    """A GUID, with or without hyphens, as a GlobalId."""
    n = int(guid.replace("-", ""), 16)
    out = []
    for _ in range(22):
        n, digit = divmod(n, 64)
        out.append(CHARS[digit])
    return "".join(reversed(out))
