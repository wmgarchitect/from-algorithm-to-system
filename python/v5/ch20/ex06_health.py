"""Five questions, five queries, one page."""

from clinic_full import build
from health import QUESTIONS
from tables import load, show

db = load(build())
for title, sql in QUESTIONS.items():
    print(f"-- {title}")
    show(db, sql)
