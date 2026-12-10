from xform import about, apply_point, chain, fmt, rotation, translation

turn = rotation((0, 0, 1), 90)
move = translation(10, 0, 0)
p = (2.0, 0.0, 0.0)

turn_then_move = chain(turn, move)
move_then_turn = chain(move, turn)
print("turn, then move:", fmt(apply_point(turn_then_move, p)))
print("move, then turn:", fmt(apply_point(move_then_turn, p)))
print("same matrix?", turn_then_move == move_then_turn)

# turning a column about its own centre, not the origin
corner = (2.3, 0.0, 0.0)  # a corner of a column centred on p
print(
    "corner, turned about p:", fmt(apply_point(about(p, turn), corner))
)
print("corner, turned about 0:", fmt(apply_point(turn, corner)))
