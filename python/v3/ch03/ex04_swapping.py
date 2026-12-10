"""One name moves between fixed values; undo is free."""

from cow import dict_set, list_add, list_set

schedule = [{"id": "W-01", "width": 1200}]
history = []


def commit(new_schedule):
    """Action: keep the current value, then move the name."""
    global schedule
    history.append(schedule)
    schedule = new_schedule


def undo():
    global schedule
    schedule = history.pop()


commit(list_add(schedule, {"id": "W-02", "width": 900}))
commit(list_set(schedule, 0, dict_set(schedule[0], "width", 1250)))
print(schedule)
undo()
print(schedule)
print(len(history), history[0])
