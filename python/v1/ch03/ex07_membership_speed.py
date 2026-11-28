"""Membership in a set does not slow down as the set grows."""
import timeit

ids = [f"E{n:05d}" for n in range(20_000)]
as_list = ids
as_set = set(ids)
probe = "E19999"

t_list = timeit.timeit(lambda: probe in as_list, number=200)
t_set = timeit.timeit(lambda: probe in as_set, number=200)
print("same answer:", (probe in as_list) == (probe in as_set))
print("set at least 100 times faster:", t_list > 100 * t_set)
