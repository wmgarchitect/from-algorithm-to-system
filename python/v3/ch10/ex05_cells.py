"""Reacting to change: a cell holds a value and tells its watchers."""


def make_cell(value):
    state = {"value": value, "watchers": []}

    def get():
        return state["value"]

    def set_(new):
        state["value"] = new
        for watcher in state["watchers"]:
            watcher(new)

    def watch(fn):
        state["watchers"].append(fn)
        fn(state["value"])

    return get, set_, watch


def derived(source_watch, f):
    """A cell whose value is always f(source value)."""
    get, set_, watch = make_cell(None)
    source_watch(lambda v: set_(f(v)))
    return get, watch


get_rooms, set_rooms, watch_rooms = make_cell([("Living", 28.0)])
get_total, watch_total = derived(
    watch_rooms, lambda rooms: sum(a for _, a in rooms)
)
watch_total(lambda total: print(f"brief: {total:.1f} of 60.0 m2"))
set_rooms(get_rooms() + [("Kitchen", 11.5)])
set_rooms(get_rooms() + [("Bedroom", 14.0), ("Study", 9.5)])
print(get_total())
