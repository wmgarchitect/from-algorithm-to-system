"""Where should the room checker run? Three options, five qualities."""

from matrix import SCORES, WEIGHTS, flips, totals

for option, total in sorted(
    totals(WEIGHTS, SCORES).items(), key=lambda kv: -kv[1]
):
    print(f"{option:<15} {total}")
for characteristic, change in flips(WEIGHTS, SCORES).items():
    print(
        f"{characteristic:<14} weight {WEIGHTS[characteristic]}:",
        f"winner changes at {change[0]} to {change[1]}"
        if change
        else "no weight from 1 to 5 changes the winner",
    )
