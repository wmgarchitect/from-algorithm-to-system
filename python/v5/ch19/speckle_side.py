"""The same idea in Speckle's own Python library. Not part of the
book's automatic tests: run by the author on 25 December 2026 with
specklepy 2026.9.3, in which these functions are already marked as
deprecated in favour of a new sending format. See the chapter."""

import json
import warnings

from specklepy.api import operations
from specklepy.objects import Base
from specklepy.transports.memory import MemoryTransport

warnings.simplefilter("ignore")

door = Base()
door.name, door.width, door.rating = "D-06", 1.0, "EI 30"
twin = Base()
twin.name, twin.width, twin.rating = "D-06", 1.0, "EI 30"
root = Base()
root.name = "Clinic doors"
root["@doors"] = [door]

print(door.get_id(), door.get_id() == twin.get_id())
print(json.dumps(json.loads(operations.serialize(door)), indent=1))
store = MemoryTransport()
root_id = operations.send(root, [store], use_default_cache=False)
stored = json.loads(store.objects[root_id])
print(len(store.objects), "objects;", stored["@doors"])
door.width = 1.1
print(door.get_id())
