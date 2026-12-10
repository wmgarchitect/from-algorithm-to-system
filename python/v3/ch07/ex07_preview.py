"""The slider stops at 900 mm. What does the designer see, and when?"""

from preview import dropping, naive, queued, simulate, versioned

for strategy in [naive, queued, dropping, versioned]:
    shown, runs = simulate(strategy)
    last_time, last = shown[-1]
    verdict = "right" if last == 900 else "WRONG"
    print(f"{strategy.__name__:<9} shows {shown}")
    print(
        f"{'':<9} final {last} mm at t={last_time} ({verdict}),"
        f" {len(runs)} analyses run"
    )
