class View:
    """Counts redraws; each costs time in proportion to the model."""

    def __init__(self, ms_per_redraw):
        self.ms, self.enabled, self.count = ms_per_redraw, True, 0

    def redraw(self):
        if self.enabled:
            self.count += 1


def add_each_and_redraw(view, n):
    """What a convenience function does: add, then redraw."""
    for _ in range(n):
        view.redraw()


def add_all_then_redraw(view, n):
    view.enabled = False
    try:
        for _ in range(n):
            view.redraw()  # ignored while disabled
    finally:
        view.enabled = True
    view.redraw()


for n in (50, 500, 5000):
    for fn in (add_each_and_redraw, add_all_then_redraw):
        view = View(ms_per_redraw=20)
        fn(view, n)
        print(
            f"{n:5} tags, {fn.__name__:20} {view.count:5} redraws"
            f" ~ {view.count * view.ms / 1000:6.2f} s"
        )
