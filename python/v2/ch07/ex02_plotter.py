"""A plotter buffer with five slots: full, wrapped, drained."""

from ring_queue import RingQueue

buffer = RingQueue(5)
for sheet in ["S1", "S2", "S3", "S4", "S5"]:
    buffer.enqueue(sheet)
buffer.show()

print(buffer.dequeue(), buffer.dequeue())
buffer.show()

buffer.enqueue("S6")
buffer.enqueue("S7")
buffer.show()

try:
    buffer.enqueue("S8")
except IndexError as error:
    print("error:", error)

print([buffer.dequeue() for _ in range(len(buffer))])
buffer.show()
