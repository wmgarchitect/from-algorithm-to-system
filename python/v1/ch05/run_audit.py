"""Audit a model file and write the report next to it in out/."""
from pathlib import Path

from auditor import audit, format_report
from model_io import load_model, write_report_csv

model_path = Path("models", "small_office.json")
elements = load_model(model_path)
issues = audit(elements)
report = write_report_csv(issues, Path("out", "small_office.csv"))
print(format_report(issues))
print(f"written: {report}")
