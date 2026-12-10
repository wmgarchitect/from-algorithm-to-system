"""Adapters for tests: the world, replaced by a few lines of memory."""


class MemoryRooms:
    def __init__(self, rooms):
        self.data = rooms

    def rooms(self, storey):
        return [dict(r) for r in self.data if r["storey"] == storey]


class FixedFactors:
    def __init__(self, table):
        self.table = table

    def factors(self):
        return dict(self.table)


class ListReport:
    def __init__(self):
        self.lines = []

    def write(self, lines):
        self.lines += lines
