"""The census of the clinic model."""

from census import census
from clinic import build

report = census(build())
print(
    f"{report['schema']}, {report['instances']} instances,"
    f" from {report['application'][:12]}"
)
print()
total = sum(report["classes"].values())
for cls, n in sorted(report["classes"].items()):
    print(f"{n:4} {cls:26}{report['untyped'][cls] or '-':>4} untyped")
print(f"{total:4} elements")
print()
for storey, n in sorted(report["storeys"].items()):
    print(f"{n:4} on {storey}")
print("proxies:", ", ".join(report["proxies"]))
print("elements without a name:", report["unnamed"])
