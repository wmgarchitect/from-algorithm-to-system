# a catalogue of 2,000 panel sizes, looked up for 500 panels
CATALOGUE = [(f"S{i:04}", 0.6 + 0.001 * i) for i in range(2000)]
built = 0


def build_index():
    global built
    built += 1
    return {round(size, 3): code for code, size in CATALOGUE}


def code_item(width):
    """Item access: the whole body runs for every panel."""
    index = build_index()
    return index.get(round(width, 3), "?")


def code_list(widths):
    """List access: set up once, then loop."""
    index = build_index()
    return [index.get(round(w, 3), "?") for w in widths]


widths = [0.6 + 0.003 * i for i in range(500)]
built = 0
a = [code_item(w) for w in widths]
print(
    f"item access: index built {built} times,"
    f" {built * len(CATALOGUE):,} entries made"
)
built = 0
b = code_list(widths)
print(
    f"list access: index built {built} time,"
    f" {built * len(CATALOGUE):,} entries made"
)
print("same codes:", a == b, a[:3])
