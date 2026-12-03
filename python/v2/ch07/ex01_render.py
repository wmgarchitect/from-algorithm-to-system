"""A render queue: a failed view goes back to the rear."""

from linked_queue import LinkedQueue

renders = LinkedQueue()
for view in ["Lobby", "Facade-N", "Atrium", "Roof"]:
    renders.enqueue(view)

fails_once = {"Facade-N"}
done = []
while not renders.is_empty():
    view = renders.dequeue()
    if view in fails_once:
        fails_once.discard(view)
        renders.enqueue(view)  # back to the rear
        print("retry later:", view)
    else:
        done.append(view)
print(done)
