"""Which spaces of a storey can reach each other at all?"""

from search import components

storey = {
    "Lobby": ["Corridor", "Stair A"],
    "Corridor": ["Lobby", "Office 1", "Office 2"],
    "Office 1": ["Corridor"],
    "Office 2": ["Corridor"],
    "Stair A": ["Lobby"],
    "Plant": ["Riser"],
    "Riser": ["Plant"],
    "Store": [],
}
for group in components(storey):
    print(len(group), group)
