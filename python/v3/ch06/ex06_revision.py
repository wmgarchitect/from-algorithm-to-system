"""Revision B of a model, and a diff that skips what is shared."""

import copy

from diff import changes, size
from model import make_model, update_space, update_storey
from nested import nested_update

rev_a = make_model()


def raise_level(storey):
    return nested_update(storey, ["elevation"], lambda e: e + 0.15)


def rename(name):
    return lambda space: nested_update(space, ["name"], lambda _: name)


rev_b = update_storey(rev_a, "L04", raise_level)
rev_b = update_space(rev_b, "L02", "2.03", rename("Meeting 2.03"))
rev_b = update_space(rev_b, "L02", "2.11", rename("Store 2.11"))

seen = []
for path in changes(rev_a, rev_b, seen=seen):
    print("/".join(path))
print(size(rev_a), "nodes in the model;", len(seen), "visited")

copied = copy.deepcopy(rev_b)
seen = []
print(len(changes(rev_a, copied, seen=seen)), "changes;", len(seen))
print(rev_a["storeys"]["L05"] is rev_b["storeys"]["L05"])
