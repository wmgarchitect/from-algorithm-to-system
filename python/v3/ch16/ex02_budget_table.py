"""How many hours can a team of five spend building, and still win
within two years? (No upkeep, full use from day one.)"""

MINUTES = [1, 5, 15, 30, 60]
USES = [1, 4, 20, 100]  # per person per month
PEOPLE, MONTHS = 5, 24

print("saved per use | " + " | ".join(f"{u:>3}/month" for u in USES))
for minutes in MINUTES:
    hours = [minutes * u * PEOPLE * MONTHS / 60 for u in USES]
    print(
        f"{minutes:>6} min     | "
        + " | ".join(f"{h:>7.0f} h" for h in hours)
    )
