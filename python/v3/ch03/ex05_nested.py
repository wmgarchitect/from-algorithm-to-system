"""A shallow copy shares the records inside it."""

from cow import dict_set, list_set


def make_windows():
    return [
        {"id": "W-01", "width": 1200},
        {"id": "W-02", "width": 1200},
        {"id": "W-03", "width": 900},
    ]


def set_width_wrong(windows, window_id, width):
    new_windows = windows.copy()
    for window in new_windows:
        if window["id"] == window_id:
            window["width"] = width
    return new_windows


def with_width(windows, window_id, width):
    for i, window in enumerate(windows):
        if window["id"] == window_id:
            changed = dict_set(window, "width", width)
            return list_set(windows, i, changed)
    return windows


windows = make_windows()
trial = set_width_wrong(windows, "W-03", 950)
print(windows[2]["width"], trial[2]["width"])

windows = make_windows()
trial = with_width(windows, "W-03", 950)
print(windows[2]["width"], trial[2]["width"])
print(trial is windows, trial[0] is windows[0], trial[2] is windows[2])
