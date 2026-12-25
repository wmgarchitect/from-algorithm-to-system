"""Class 3: the rule needs the graph of rooms."""

from clinic_full import build
from rules import step_free

model = build()
for least in (0.85, 0.80):
    results = list(step_free(model, least))
    failed = [r.subject for r in results if r.outcome == "fail"]
    passed = [r.subject for r in results if r.outcome == "pass"]
    print(f"doors of at least {least:.2f} m clear:")
    print("  reached:", ", ".join(passed))
    print("  not reached:", ", ".join(failed) or "-")
