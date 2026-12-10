"""Chapter 4.20 task: the request handler of the tributary service.

A request body is a JSON object:

    {"columns": [[x, y], ...],
     "slab": {"width": w, "depth": d},
     "cell": c}

"cell" may be left out (0.25). The handler checks the request
against these rules, in this order, and stops at the first problem:

1. The body is JSON and an object, with only the keys above.
2. "slab" is an object with exactly "width" and "depth", each a
   finite number above 0 and at most 1000.
3. "cell", if given, is a finite number above 0 and at most the
   smaller of width and depth.
4. The grid has at most 250,000 cells:
   ceil(width / cell) * ceil(depth / cell).
5. "columns" is a list of 1 to 500 pairs of finite numbers, each
   inside the slab (0 <= x <= width, 0 <= y <= depth).

Numbers are ints or floats; True and False are not numbers.
"""


def handle(body: str) -> tuple[int, str]:
    """Return (status, response body). On success: 200 and
    {"areas": [...], "total": t}, areas from tributary_areas in
    column order, areas and total rounded to 3 decimals. On a bad
    request: 400 and {"error": "..."} describing the first problem.
    The response is always valid JSON, and handle never raises."""
    raise NotImplementedError("Chapter 4.20 task")
