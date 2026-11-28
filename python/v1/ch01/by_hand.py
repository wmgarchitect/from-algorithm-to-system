"""By hand: predict every printed line before you run this."""
import copy

doors = [{"tag": "D1", "size": [900, 2100]}]
plan_a = doors
plan_b = list(doors)
plan_c = copy.deepcopy(doors)

doors[0]["size"][0] = 1000
doors.append({"tag": "D2", "size": [800, 2100]})
plan_b[0] = {"tag": "D1", "size": [1200, 2100]}

print(len(plan_a), len(plan_b), len(plan_c))
print(doors[0]["size"][0], plan_b[0]["size"][0])
print(plan_c[0]["size"][0])
print(plan_a is doors, plan_b[0] is doors[0])
