"""The tributary service for Grasshopper's Hops component.

Runs with the ghhops-server package (pip install ghhops-server) and
rhino3dm; not run by the automatic tests. Start it with
`python hops_app.py`, then point a Hops component in Grasshopper at
http://localhost:5000/tributary.
"""

import ghhops_server as hs
from tributary import tributary_areas

hops = hs.Hops()


@hops.component(
    "/tributary",
    name="Tributary",
    description="Tributary areas of columns on a rectangular slab",
    inputs=[
        hs.HopsPoint(
            "Columns",
            "C",
            "Column points",
            access=hs.HopsParamAccess.LIST,
        ),
        hs.HopsNumber("Width", "W", "Slab width"),
        hs.HopsNumber("Depth", "D", "Slab depth"),
    ],
    outputs=[
        hs.HopsNumber(
            "Areas",
            "A",
            "Area per column",
            access=hs.HopsParamAccess.LIST,
        ),
    ],
)
def tributary(columns, width, depth):
    cols = [(p.X, p.Y) for p in columns]
    return tributary_areas(cols, width, depth, cell=0.25)


if __name__ == "__main__":
    hops.start(debug=False)
