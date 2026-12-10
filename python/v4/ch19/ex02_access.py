from gh import show, tree

widths = tree([1.2, 1.5, 1.8], [2.0, 2.4])
calls = 0


def average(values):
    global calls
    calls += 1
    if not isinstance(values, list):  # one item, not a list
        return values
    return round(sum(values) / len(values), 3)


# item access: Grasshopper calls the script once per item
calls, out = 0, {}
for path, branch in widths.items():
    out[path] = [average(w) for w in branch]
print(f"item access: {calls} calls  {show(out)}")

# list access: once per branch, with the whole list
calls, out = 0, {}
for path, branch in widths.items():
    out[path] = [average(branch)]
print(f"list access: {calls} calls  {show(out)}")

# tree access: once, with the whole tree; the script walks it
calls = 0
every = [w for p in sorted(widths) for w in widths[p]]
print(
    f"tree access: one call, average of all {average(every)}"
    f" ({calls} call)"
)
