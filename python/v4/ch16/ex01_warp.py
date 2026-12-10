from panels import grid, warp


def canopy(u, v):
    """A freeform canopy, 24 x 16 m, with a saddle and a bulge."""
    x, y = 24 * u, 16 * v
    z = (
        4
        + 1.5 * (u - 0.5) * (v - 0.5) * 8
        + 1.2 * (1 - (2 * u - 1) ** 2)
    )
    return (x, y, z)


for nu, nv in ((6, 4), (12, 8), (24, 16), (48, 32)):
    w = [warp(*p) for p in grid(canopy, nu, nv)]
    size = 24 / nu
    print(
        f"{nu * nv:5} panels of {size:4.2f} m: worst warp"
        f" {max(w) * 1000:6.1f} mm"
    )
