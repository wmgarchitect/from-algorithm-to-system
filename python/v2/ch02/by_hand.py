"""By hand: predict every line this script prints, then run it."""

rooms = list(range(16))

count = 0
for _a in rooms:
    for _b in rooms:
        count += 1
print(count)

count = 0
for _a in rooms:
    count += 1
for _b in rooms:
    count += 1
print(count)

n, count = len(rooms), 0
while n > 0:
    n //= 2
    count += 1
print(count)

count = 0
for i in range(len(rooms)):
    for _j in range(i):
        count += 1
print(count)
