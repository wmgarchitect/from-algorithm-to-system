"""Predict every line before you run it."""

weights = {"speed": 3, "cost": 1}
a = {"speed": 4, "cost": 2}
b = {"speed": 2, "cost": 5}


def total(scores, w):
    return sum(w[k] * scores[k] for k in w)


print(total(a, weights), total(b, weights))
weights["cost"] = 3
print(total(a, weights), total(b, weights))
status = "Superseded by ADR-0007"
print(status.split()[0].lower(), int(status.split("-")[-1]))
print(f"{7:04}", "ADR-0012".removeprefix("ADR-").lstrip("0"))
