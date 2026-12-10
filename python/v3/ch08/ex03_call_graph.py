"""The two versions' call graphs, read from their source."""

from callgraph import builtins_in, calls_in

print(calls_in("ex01_stair_v1.py"))
print(builtins_in("ex01_stair_v1.py", "stair_report"))
for name, called in calls_in("stair.py").items():
    print(f"{name:<14} -> {', '.join(called) or '-'}")
print(builtins_in("stair.py", "flights"))
print(builtins_in("stair.py", "rise_between"))
