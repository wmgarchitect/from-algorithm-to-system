"""Acceptance tests for the chapter 4.20 task: the service handler."""

import json
import os
import sys
from importlib import import_module
from pathlib import Path


HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def good(**changes):
    req = {
        "columns": [[0, 0], [6, 0], [0, 6], [6, 6]],
        "slab": {"width": 6, "depth": 6},
        "cell": 0.5,
    }
    req.update(changes)
    return req


def call(req):
    body = req if isinstance(req, str) else json.dumps(req)
    status, text = task.handle(body)
    return status, json.loads(text)


def bad(req):
    status, out = call(req)
    assert status == 400, out
    assert set(out) == {"error"} and isinstance(out["error"], str)


def test_a_good_request():
    status, out = call(good())
    assert status == 200
    assert out == {"areas": [9.0, 9.0, 9.0, 9.0], "total": 36.0}


def test_default_cell_and_column_order():
    req = good(columns=[[4.5, 3], [0, 3]])
    del req["cell"]
    status, out = call(req)
    assert status == 200
    assert out["areas"] == [22.5, 13.5] and out["total"] == 36.0


def test_not_json_or_not_an_object():
    for body in ("", "{", "[]", "null", "42", '"slab"'):
        bad(body)


def test_unknown_keys():
    bad(good(units="mm"))
    bad(good(slab={"width": 6, "depth": 6, "height": 3}))


def test_sizes_in_range():
    for w in (0, -6, 1000.5):
        bad(good(slab={"width": w, "depth": 6}))
    bad(good(slab={"width": -6, "depth": -6}, columns=[[-1, -1]]))
    bad(good(cell=0))
    bad(good(cell=6.5))
    status, _ = call(good(slab={"width": 1000, "depth": 6}, cell=1))
    assert status == 200
    status, _ = call(good(cell=6))
    assert status == 200


def test_not_numbers():
    bad(good(slab={"width": "6", "depth": 6}))
    bad(good(slab={"width": True, "depth": 6}, columns=[[0, 0]]))
    bad(good(cell=True))
    bad(good(columns=[[0, 0], [False, 1]]))
    for text in (
        '{"columns": [[0, 0]], "slab": {"width": NaN, "depth": 6}}',
        '{"columns": [[0, Infinity]], "slab": '
        '{"width": 6, "depth": 6}}',
    ):
        bad(text)


def test_too_many_cells():
    bad(good(slab={"width": 1000, "depth": 1000}, cell=0.25))
    status, _ = call(good(slab={"width": 500, "depth": 500}, cell=1))
    assert status == 200


def test_empty_columns():
    bad(good(columns=[]))


def test_columns_shape_count_and_position():
    bad(good(columns="0,0"))
    bad(good(columns=[[0, 0, 0]]))
    bad(good(columns=[[0, 0]] * 501))
    bad(good(columns=[[0, 0], [6.01, 3]]))
    bad(good(columns=[[0, -0.5]]))
    status, _ = call(good(columns=[[6, 6]]))
    assert status == 200


def test_ints_and_floats_both_accepted():
    req = good(
        columns=[[0, 0.0], [6.0, 6]],
        slab={"width": 6.0, "depth": 6},
        cell=1,
    )
    status, out = call(req)
    assert status == 200 and out["total"] == 36.0


def test_never_raises_and_always_json():
    bodies = [
        '{"slab": []}',
        '{"columns": "abc", "slab": {"width": 5, "depth": 5}}',
        '{"columns": [[0]], "slab": {"width": 5, "depth": 5}}',
        "\x00",
        "[[[[[]]]]]",
    ]
    for body in bodies:
        status, text = task.handle(body)
        assert status in (200, 400)
        json.loads(text)


def test_rounded_to_three_decimals():
    from tributary import tributary_areas

    cols = [[0, 0], [1, 1], [0.3, 0.9]]
    status, out = call(
        {
            "columns": cols,
            "slab": {"width": 1, "depth": 1},
            "cell": 0.03,
        }
    )
    exact = tributary_areas(cols, 1, 1, 0.03)
    assert status == 200
    assert out["areas"] == [round(a, 3) for a in exact]
    assert out["total"] == round(sum(exact), 3)
