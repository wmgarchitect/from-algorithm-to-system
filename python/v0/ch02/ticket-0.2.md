Ticket 0.2: stair_flights

Why: plans need the number of risers in each flight of a stair,
from the storey height alone, under the rules we design to.

What: stair_flights(floor_to_floor, max_riser=0.180,
max_per_flight=16) returns a list with the risers in each flight.

Rules:
- Use the fewest risers that keep every riser at or below
  max_riser. All risers are equal.
- Use the fewest flights that keep every flight at or below
  max_per_flight risers.
- Share risers between flights as evenly as possible; where
  flights differ, the larger ones come first.
- A floor_to_floor that is zero or negative raises ValueError.

Done when: the tests in tests/test_ticket.py pass, unchanged.
Out of scope: treads, landings, width, the comfort rule.
