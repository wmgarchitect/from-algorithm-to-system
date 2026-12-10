"""Interface size against work done, for the two name modules."""

from depth import interface_and_body

for path in ["names_shallow.py", "names_deep.py"]:
    size = interface_and_body(path)
    things = size["functions"] + size["params"]
    print(
        f"{path:<17} {size}  lines per interface item: "
        f"{size['body'] / things:.1f}"
    )
