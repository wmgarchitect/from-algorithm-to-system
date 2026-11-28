"""Functions receive references, not copies."""


def tag_external(names):
    names.append("EXTERNAL")          # changes the caller's list
    return names


def rename(name):
    name = name.upper()               # rebinds the local name only
    return name


layers = ["A-WALL"]
tag_external(layers)
print(layers)

label = "lobby"
rename(label)
print(label)


def log_issue(message, report=[]):    # the default is built once
    report.append(message)
    return report


first = log_issue("Missing FireRating on W1")
second = log_issue("Door D1 below 900 mm")
print(second)
print(first is second)
