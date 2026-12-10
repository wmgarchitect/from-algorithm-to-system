"""An old office script: it works, and it keeps what you give it."""

kept = []


def legacy_round(windows):
    for window in windows:
        window["width"] = round(window["width"] / 50) * 50
    kept.append(windows)  # for its own end-of-day report
    return windows


def legacy_reset():
    for windows in kept:
        windows.clear()
