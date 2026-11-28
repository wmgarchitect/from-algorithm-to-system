"""Two names, one list: assignment binds a name to an object."""

ground_floor = ["Lobby", "Cafe", "Bike store"]
schedule = ground_floor          # no copy: a second label

ground_floor.append("Plant room")
print(schedule)
print(schedule is ground_floor)
