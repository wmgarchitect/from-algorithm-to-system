"""The right-hand side runs before any name is bound."""


def room_area(room):
    print(f"measuring {room['name']}")
    return room["width"] * room["depth"]


lobby = {"name": "Lobby", "width": 8.0}      # depth is missing

try:
    area = room_area(lobby)
except KeyError as err:
    print("failed on key:", err)

print("area" in globals())
