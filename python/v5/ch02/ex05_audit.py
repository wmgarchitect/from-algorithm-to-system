"""The consultant's file: the clinic, after three accidents."""

from pathlib import Path

from audit import audit

text = Path("clinic.ifc").read_text()
start = text.index("#23=")
text = text[:start] + text[text.index("#30=") :]  # the type is gone
text = text.replace("1s$E0tmK9Kg8rnzUP8MXIa", "2RLboZXr9O3fiVfJfzhN5Q")
text = text.replace(
    "ENDSEC;\nEND-ISO",
    "#50=IFCPROPERTYSINGLEVALUE('Acoustic',$,IFCLABEL('Rw 32'),$);\n"
    "ENDSEC;\nEND-ISO",
)

report = audit(text)
print(
    f"{report['schema']} from {report['application']!r}, "
    f"{report['instances']} instances"
)
print(
    "doors:",
    report["entities"]["IFCDOOR"],
    " door types:",
    report["entities"]["IFCDOORTYPE"],
)
for source, missing in report["dangling"]:
    print(f"#{source} refers to #{missing}, which is not in the file")
for guid in report["repeated_guids"]:
    print("GlobalId used more than once:", guid)
print(
    "referred to by nothing:",
    " ".join(f"#{i}" for i in report["loose"]),
)
