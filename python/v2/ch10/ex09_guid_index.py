"""A GUID index: duplicates and broken host references in O(n)."""

# fmt: off
elements = [
    {"guid":"0aK3x", "kind":"Wall", "name":"W-101", "host":None},
    {"guid":"1Bq7m", "kind":"Wall", "name":"W-102", "host":None},
    {"guid":"2Zc9p", "kind":"Door", "name":"D-101", "host":"0aK3x"},
    {"guid":"3Yd2r", "kind":"Window", "name":"N-101", "host":"1Bq7m"},
    {"guid":"4Xe5s", "kind":"Door", "name":"D-102", "host":"9Qq0z"},
    {"guid":"2Zc9p", "kind":"Door", "name":"D-103", "host":"1Bq7m"},
]
# fmt: on

index: dict[str, dict] = {}
duplicates = []
for el in elements:  # pass 1: build the index
    if el["guid"] in index:
        duplicates.append((el["guid"], el["name"]))
    else:
        index[el["guid"]] = el
print(len(index), "unique; repeated:", duplicates)

hosted: dict[str, list[str]] = {}
for el in elements:  # pass 2: every reference is one lookup
    host = el["host"]
    if host is None:
        continue
    if host in index:
        hosted.setdefault(index[host]["name"], []).append(el["name"])
    else:
        print(f"{el['name']}: host {host} not in model")
print(hosted)
