"""Predict every line before you run it."""

import copy

a = [{"w": 900}, {"w": 1200}]
b = a
c = a.copy()
d = copy.deepcopy(a)
b.append({"w": 600})
c[0]["w"] = 950
d[1]["w"] = 1500
print(len(a), len(c), len(d))
print(a[0]["w"], d[0]["w"], a[1]["w"])

t = (1, 2)
u = t
u += (3,)
print(t, u, t is u)

x = [1, 2]
y = x
y += [3]
print(x, x is y)
