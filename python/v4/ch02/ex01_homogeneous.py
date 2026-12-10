from xform import apply_point, apply_vector, fmt, show, translation

move = translation(10.0, 5.0, 0.0)
show(move)

column = (2.0, 3.0, 0.0)  # a point: where the column stands
facing = (0.0, 1.0, 0.0)  # a vector: which way it faces
print("column:", fmt(apply_point(move, column)))
print("facing:", fmt(apply_vector(move, facing)))
