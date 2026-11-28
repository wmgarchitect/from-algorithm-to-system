"""By hand: predict every printed line before you run this."""
from dataclasses import dataclass, field


class Slab:
    finishes = []

    def __init__(self, slab_id, thickness=200):
        self.id = slab_id
        self.thickness = thickness


@dataclass
class Opening:
    width: int
    height: int = 2100
    tags: list = field(default_factory=list)


s1, s2 = Slab("S1"), Slab("S2", 250)
s1.finishes.append("screed")
s2.thickness += 50
print(s2.finishes, s1.thickness, s2.thickness)
print(Opening(900) == Opening(900, 2100))
o = Opening(1000)
o.tags.append("fire exit")
print(Opening(1000).tags, o)
print(Slab("S3") == Slab("S3"))
