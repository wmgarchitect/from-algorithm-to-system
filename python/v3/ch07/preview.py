"""Four ways to show the result of a slow analysis as a slider moves."""

from clock import make_clock

MOVES = [(0, 300, 7), (1, 600, 2), (2, 900, 4)]  # (time, depth, cost)


def simulate(strategy):
    after, run_all, now = make_clock()
    shown, runs = [], []

    def analyse(depth, cost, on_done):
        runs.append(depth)
        after(cost, lambda: on_done(depth))

    def display(depth):
        shown.append((now(), depth))

    on_move = strategy(analyse, display)
    for t, depth, cost in MOVES:
        after(t, lambda d=depth, c=cost: on_move(d, c))
    run_all()
    return shown, runs


def naive(analyse, display):
    def on_move(depth, cost):
        analyse(depth, cost, display)

    return on_move


def queued(analyse, display, keep_all=True):
    pending, state = [], {"busy": False}

    def run_next():
        if state["busy"] or not pending:
            return
        state["busy"] = True
        depth, cost = pending.pop(0)
        analyse(depth, cost, finished)

    def finished(depth):
        display(depth)
        state["busy"] = False
        run_next()

    def on_move(depth, cost):
        if not keep_all:
            pending.clear()  # a newer move makes waiting ones obsolete
        pending.append((depth, cost))
        run_next()

    return on_move


def dropping(analyse, display):
    return queued(analyse, display, keep_all=False)


def versioned(analyse, display):
    state = {"asked": 0, "shown": 0}

    def on_move(depth, cost):
        state["asked"] += 1
        version = state["asked"]

        def arrived(result):
            if version > state["shown"]:  # ignore anything older
                state["shown"] = version
                display(result)

        analyse(depth, cost, arrived)

    return on_move
