from rules import automaton

# a perforated screen: each row of 31 panels follows from the one
# below by a cellular automaton rule
start = [0] * 31
start[15] = 1
for rule in (90, 30):
    print(f"rule {rule}:")
    rows = automaton(rule, start, 11)
    for row in reversed(rows):  # top row printed first
        print("  " + "".join("#" if c else "." for c in row))
    print(f"  open panels: {sum(map(sum, rows))} of {31 * len(rows)}")
