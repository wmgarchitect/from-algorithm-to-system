"""Real threads: isolate, hand over through a queue, or lock."""

import queue
import threading
from concurrent.futures import ThreadPoolExecutor

MODELS = {
    "block_a": ["W-1", "", ""],
    "block_b": ["S-1", ""],
    "block_c": ["", "", "", "C-4"],
}


def count_untagged(name):  # touches nothing shared
    return name, sum(1 for guid in MODELS[name] if guid == "")


with ThreadPoolExecutor(max_workers=3) as pool:
    counts = dict(pool.map(count_untagged, sorted(MODELS)))
print(counts, sum(counts.values()))

lines = queue.Queue()
written = []


def writer():  # the only timeline that touches the "file"
    while (line := lines.get()) is not None:
        written.append(line)


def producer(name):
    for i in range(500):
        lines.put(f"{name}:{i}")


owner = threading.Thread(target=writer)
owner.start()
producers = [
    threading.Thread(target=producer, args=(n,)) for n in "ABC"
]
for t in producers:
    t.start()
for t in producers:
    t.join()  # a cut: wait for all three
lines.put(None)
owner.join()
in_order = all(
    [int(x.split(":")[1]) for x in written if x[0] == n]
    == list(range(500))
    for n in "ABC"
)
print(len(written), "lines; each producer's lines in order:", in_order)

total = {"n": 0}
lock = threading.Lock()


def add_many():
    for _ in range(100_000):
        with lock:  # read and write as one step
            total["n"] += 1


workers = [threading.Thread(target=add_many) for _ in range(4)]
for t in workers:
    t.start()
for t in workers:
    t.join()
print(total)
