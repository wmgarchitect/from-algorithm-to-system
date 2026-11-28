"""Write and read text with an explicit encoding, inside `with`."""
from pathlib import Path

out = Path("out")
out.mkdir(exist_ok=True)
notes = out / "site_notes.txt"

with open(notes, "w", encoding="utf-8") as f:
    f.write("Bölüm 3: east facade\n")
    f.write("Cracked glazing on L02, grid C-D\n")

with open(notes, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.rstrip("\n"))

print(notes.read_text(encoding="utf-8").count("\n"))
notes.write_text("Replaced\n", encoding="utf-8")
print(notes.read_text(encoding="utf-8"), end="")
