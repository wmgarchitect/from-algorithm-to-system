"""By hand: predict every printed line before you run this."""
import inventory
from inventory import add, count
import inventory as inv

add()
add()
print(count, inventory.count, inv.count)
print(inv is inventory)
print(__name__, inventory.__name__)
print(callable(add), add.__module__)
