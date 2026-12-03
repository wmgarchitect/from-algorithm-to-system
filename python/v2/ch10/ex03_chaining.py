"""The chained table at work: buckets, a replaced value, a resize."""

from hash_table import HashTable

table = HashTable(buckets=4)
for tag, width in [("D-101", 900), ("D-102", 1000), ("W-201", 1200)]:
    table.put(tag, width)
print(table.chain_lengths(), len(table), table.resizes)

table.put("D-101", 950)  # same key: value replaced, size unchanged
table.put("W-202", 1500)  # 4 keys in 4 buckets: load 1.0 > 0.75
print(table.chain_lengths(), len(table), table.resizes)

print(table.get("D-101"), "W-202" in table, "W-999" in table)
table.delete("D-102")
print(sorted(table), len(table))
