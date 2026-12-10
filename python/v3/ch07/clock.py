"""A simulated clock: deferred jobs run when their time comes."""


def make_clock():
    state = {"now": 0, "seq": 0}
    events = []

    def after(delay, fn):
        state["seq"] += 1
        events.append((state["now"] + delay, state["seq"], fn))

    def run_all():
        while events:
            events.sort()
            when, _, fn = events.pop(0)
            state["now"] = when
            fn()

    def now():
        return state["now"]

    return after, run_all, now
