"""The whole file: its header and what it contains."""

from collections import Counter
from pathlib import Path

from step import read

header, instances = read(Path("clinic.ifc").read_text())
print("schema:", header["FILE_SCHEMA"][0][0])
print("written with:", header["FILE_NAME"][5])
print("instances:", len(instances), " highest id:", max(instances))
for entity, n in sorted(
    Counter(i.entity for i in instances.values()).items()
):
    print(f"{n:3} {entity}")
print("project name:", instances[3].args[2])
print("second door: ", instances[31].args[2])
