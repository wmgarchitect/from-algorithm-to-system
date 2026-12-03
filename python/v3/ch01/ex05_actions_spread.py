"""One read of shared data makes every caller an action."""

PROJECT = {"revision": "B"}  # shared and mutable


def revision():
    return PROJECT["revision"]  # action: reads shared data


def title(sheet):
    return f"{sheet} rev {revision()}"  # action: calls one


def titles(sheets):
    return [title(s) for s in sheets]  # action: calls one


print(titles(["A-101", "A-102"]))
PROJECT["revision"] = "C"  # somewhere else in the program
print(titles(["A-101", "A-102"]))


def title_for(sheet, rev):
    return f"{sheet} rev {rev}"  # calculation: rev is an input


def titles_for(sheets, rev):
    return [title_for(s, rev) for s in sheets]


print(titles_for(["A-101"], "C") == titles_for(["A-101"], "C"))
