"""A write turned into a read: copy, change the copy, return it."""

from cow import dict_set, list_remove_at

windows = [
    {"id": "W-01", "type": "A", "width": 1200},
    {"id": "W-02", "type": "A", "width": 1200},
    {"id": "W-03", "type": "B", "width": 900},
]


def index_of(windows, window_id):
    for i, window in enumerate(windows):
        if window["id"] == window_id:
            return i
    return None


def without_window(windows, window_id):
    i = index_of(windows, window_id)
    if i is None:
        return windows
    return list_remove_at(windows, i)


shorter = without_window(windows, "W-02")
print(len(windows), len(shorter))
print(without_window(windows, "W-99") is windows)
retyped = dict_set(windows[2], "type", "C")
print(windows[2]["type"], retyped["type"])
