"""Acceptance tests for the chapter 4.15 task: force densities."""

import copy
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def close(p, q, tol=1e-9):
    return all(abs(a - b) <= tol for a, b in zip(p, q, strict=True))


def net(n, rng=None):
    """An n x n grid of nodes on a square, edges along the grid,
    numbered with the boundary first (as many tools do), or in a
    random order when rng is given."""
    nodes = [
        (float(i), float(j), 0.0) for i in range(n) for j in range(n)
    ]
    edges = []
    for i in range(n):
        for j in range(n):
            a = i * n + j
            if i + 1 < n:
                edges.append((a, a + n))
            if j + 1 < n:
                edges.append((a, a + 1))
    order = list(range(n * n))
    if rng is not None:
        rng.shuffle(order)  # renumber so supports are scattered
    else:
        edge = [k for k, (x, y, _) in enumerate(nodes)
                if x in (0, n - 1) or y in (0, n - 1)]  # fmt: skip
        order = edge + [k for k in order if k not in edge]
    new = {old: k for k, old in enumerate(order)}
    nodes = [nodes[order[k]] for k in range(n * n)]
    edges = [(new[a], new[b]) for a, b in edges]
    return nodes, edges


def boundary(nodes, n):
    return {
        k
        for k, (x, y, _) in enumerate(nodes)
        if x in (0, n - 1) or y in (0, n - 1)
    }


def test_one_node_between_two_supports():
    nodes = [(0, 0, 0), (2, 0, 0), (9, 9, 9)]
    out = task.force_density(nodes, [(0, 2), (2, 1)], [1, 1], {0, 1},
                             {2: (0, 0, -1)})  # fmt: skip
    assert close(out[2], (1, 0, -0.5))


def test_unequal_densities_pull_harder():
    nodes = [(0, 0, 0), (4, 0, 0), (0, 0, 0)]
    out = task.force_density(nodes, [(0, 2), (2, 1)], [3, 1], {0, 1})
    assert close(out[2], (1, 0, 0))


def test_supports_need_not_come_first():
    nodes = [(5, 5, 5), (0, 0, 0), (2, 0, 0)]
    out = task.force_density(nodes, [(1, 0), (0, 2)], [1, 1], {1, 2},
                             {0: (0, 0, -1)})  # fmt: skip
    assert close(out[0], (1, 0, -0.5))


def test_unloaded_grid_stays_flat_and_balanced():
    nodes, edges = net(5)
    fixed = boundary(nodes, 5)
    out = task.force_density(nodes, edges, [1.0] * len(edges), fixed)
    assert all(close(out[k], nodes[k]) for k in range(len(nodes)))


def test_loaded_grid_with_scattered_supports():
    rng = random.Random(151)
    for _ in range(5):
        nodes, edges = net(6, rng)
        fixed = boundary(nodes, 6)
        q = [rng.uniform(0.5, 2) for _ in edges]
        loads = {
            k: (0, 0, -0.3) for k in range(len(nodes)) if k not in fixed
        }
        out = task.force_density(nodes, edges, q, fixed, loads)
        assert task.residual(out, edges, q, fixed, loads) < 1e-9
        assert all(out[k][2] < 0 for k in loads)


def test_supports_do_not_move():
    nodes, edges = net(4)
    fixed = boundary(nodes, 4)
    out = task.force_density(nodes, edges, [2.0] * len(edges), fixed,
                             {5: (0, 0, -1)})  # fmt: skip
    assert all(out[k] == tuple(map(float, nodes[k])) for k in fixed)


def test_edge_forces():
    nodes = [(0, 0, 0), (3, 4, 0), (3, 4, 12)]
    assert task.edge_forces(nodes, [(0, 1), (1, 2)], [2, 0.5]) == [
        10.0,
        6.0,
    ]


def test_shape_is_linear_in_the_loads():
    nodes, edges = net(5)
    fixed = boundary(nodes, 5)
    q = [1.0] * len(edges)
    one = task.force_density(nodes, edges, q, fixed, {12: (0, 0, -1)})
    two = task.force_density(nodes, edges, q, fixed, {12: (0, 0, -2)})
    assert abs(two[12][2] - 2 * one[12][2]) < 1e-12


def test_no_support_raises():
    with pytest.raises(ValueError):
        task.force_density([(0, 0, 0), (1, 0, 0)], [(0, 1)], [1], set())


def test_unconnected_free_node_raises():
    nodes = [(0, 0, 0), (1, 0, 0), (5, 5, 5)]
    with pytest.raises(ValueError):
        task.force_density(nodes, [(0, 1)], [1], {0})


def test_loads_on_supports_are_ignored():
    nodes = [(0, 0, 0), (2, 0, 0), (9, 9, 9)]
    edges = [(0, 2), (2, 1)]
    loads = {0: (5, 5, 5), 2: (0, 0, -1)}
    out = task.force_density(nodes, edges, [1, 1], {0, 1}, loads)
    assert close(out[2], (1, 0, -0.5))
    assert task.residual(out, edges, [1, 1], {0, 1}, loads) < 1e-12


def test_inputs_untouched():
    nodes, edges = net(4)
    fixed = boundary(nodes, 4)
    q = [1.0] * len(edges)
    loads = {5: (0, 0, -1)}
    keep = copy.deepcopy((nodes, edges, q, fixed, loads))
    task.force_density(nodes, edges, q, fixed, loads)
    assert (nodes, edges, q, fixed, loads) == keep
