"""Two more primitives: wait for all (a cut), and act only once."""

from clock import make_clock

after, run_all, now = make_clock()


def make_cut(count, on_all_done):
    state = {"left": count}

    def done():
        state["left"] -= 1
        if state["left"] == 0:
            on_all_done()

    return done


results = {}


def report():
    print(f"t={now()} report:", results)


done = make_cut(3, report)
for name, cost, value in [
    ("walls", 4, 120),
    ("slabs", 7, 48),
    ("doors", 2, 31),
]:

    def finish(name=name, value=value):
        results[name] = value
        print(f"t={now()} {name} done")
        done()

    after(cost, finish)
run_all()


def just_once(action):
    state = {"done": False}

    def wrapper(*args):
        if not state["done"]:
            state["done"] = True
            return action(*args)

    return wrapper


warn = just_once(lambda msg: print("warning:", msg))
for _ in range(3):
    warn("model has no project north")
