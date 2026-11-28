"""One deepcopy of the list keeps shared parts shared."""
import copy

fire_spec = {"FireRating": "REI60"}
walls = [{"id": "W1", "pset": fire_spec},
         {"id": "W2", "pset": fire_spec}]

together = copy.deepcopy(walls)
apart = [copy.deepcopy(w) for w in walls]

print(together[0]["pset"] is together[1]["pset"])
print(apart[0]["pset"] is apart[1]["pset"])
