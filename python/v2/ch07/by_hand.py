"""By hand: predict every line this script prints, then run it."""

from collections import deque

from ring_queue import RingQueue

q = RingQueue(3)
for job in ["J1", "J2", "J3"]:
    q.enqueue(job)
print(q.dequeue(), q.is_full())
q.enqueue("J4")
q.show()

d = deque(["A", "B", "C"], maxlen=3)
d.append("D")
d.appendleft("Z")
print(list(d), d.popleft())
