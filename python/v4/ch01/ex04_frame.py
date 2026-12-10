from frame import Frame
from vec import Pt, angle

# surveyed on site, in site coordinates (metres)
a1 = Pt(412.500, 268.300, 0.0)  # grid A / grid 1
on_1 = Pt(437.941, 284.198, 0.0)  # 30 m along grid 1
on_a = Pt(402.882, 283.515, 0.0)  # 18 m along grid A

print(f"surveyed corner: {angle(on_1 - a1, on_a - a1):.2f} deg")
grid = Frame.from_points(a1, on_1, on_a)
print("x:", grid.x)
print("y:", grid.y)
print("z:", grid.z)
print(f"frame corner:    {angle(grid.x, grid.y):.2f} deg")

column = Pt(430.000, 290.000, 0.0)
local = grid.to_local(column)
print("column, building coordinates:", local)
print("back on site:", grid.to_world(local))
