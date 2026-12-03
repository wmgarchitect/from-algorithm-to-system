"""One push and two pops, with the array after each step."""

from heap import MinHeap

heap = MinHeap([1, 3, 2, 7, 5, 9, 8])
print("start:   ", heap.as_list())

heap.swaps = 0
heap.push(4)
print("push 4:  ", heap.as_list(), "swaps", heap.swaps)

for _ in range(2):
    heap.swaps = 0
    top = heap.pop()
    print(f"pop -> {top}:", heap.as_list(), "swaps", heap.swaps)
