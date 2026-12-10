"""An older export overwrites a newer one; a queue restores order."""

from clock import make_clock

after, run_all, now = make_clock()
disk = {"rooms.csv": "empty"}
log = []


def export(version, cost, on_done):
    def finish():
        disk["rooms.csv"] = version
        log.append((now(), version))
        on_done()

    after(cost, finish)


def nothing():
    pass


export("v1: 40 rooms", 5, nothing)
export("v2: 12 rooms", 2, nothing)
run_all()
print(log, disk)


def make_queue(worker):
    items = []
    state = {"busy": False}

    def run_next():
        if state["busy"] or not items:
            return
        state["busy"] = True
        worker(items.pop(0), done)

    def done():
        state["busy"] = False
        run_next()

    def submit(job):
        items.append(job)
        run_next()

    return submit


def export_worker(job, done):
    version, cost = job
    export(version, cost, done)


log.clear()
after, run_all, now = make_clock()  # a fresh clock from 0
submit = make_queue(export_worker)
submit(("v1: 40 rooms", 5))
submit(("v2: 12 rooms", 2))
run_all()
print(log, disk)
