"""A cutting list as a chain: enrich, select, group, total."""

from collections import Counter
from math import ceil

STOCK = 4.8  # longest bar the supplier keeps, m
WASTE = 0.10  # allowance for offcuts and defects


def with_splice_flag(member):
    copy = dict(member)
    copy["spliced"] = member["len"] > STOCK
    return copy


def group_by(items, key_of):
    groups = {}
    for item in items:
        groups.setdefault(key_of(item), []).append(item)
    return groups


def bars_for(total_len):
    return ceil(total_len * (1 + WASTE) / STOCK)


def row_for(section, group):
    total = round(sum(m["len"] for m in group), 2)
    return (section, len(group), total, bars_for(total))


def schedule(members):
    groups = group_by(members, lambda m: m["section"])
    rows = [row_for(sec, group) for sec, group in groups.items()]
    return sorted(rows, key=lambda row: row[2], reverse=True)


def roles(members):
    return Counter(m["role"] for m in members)
