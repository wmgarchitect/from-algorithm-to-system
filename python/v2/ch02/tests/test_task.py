"""Acceptance tests for the chapter 2.2 task. Do not change them."""

import math

import pytest

from task import growth_class

SIZES = [1_000, 2_000, 4_000, 8_000]


def run(f):
    return growth_class(SIZES, [f(n) for n in SIZES])


def test_constant():
    assert run(lambda n: 7) == "O(1)"


def test_logarithmic():
    assert run(lambda n: math.ceil(math.log2(n))) == "O(log n)"


def test_linear():
    assert run(lambda n: 3 * n) == "O(n)"


def test_n_log_n():
    assert run(lambda n: round(n * math.log2(n))) == "O(n log n)"


def test_quadratic():
    assert run(lambda n: n * (n - 1) // 2) == "O(n^2)"


def test_cubic():
    assert run(lambda n: n**3 + 10) == "O(n^3)"


def test_faster_than_any_polynomial():
    sizes = [10, 20, 40]
    steps = [2**n for n in sizes]
    assert growth_class(sizes, steps) == "worse than polynomial"


def test_only_the_largest_sizes_decide():
    # 2n + 5000: the constant hides the line at small sizes
    sizes = [1_000 * 2**k for k in range(7)]
    steps = [2 * n + 5_000 for n in sizes]
    assert growth_class(sizes, steps) == "O(n)"


def test_sizes_must_double():
    with pytest.raises(ValueError, match="double"):
        growth_class([1_000, 2_000, 3_000], [1, 2, 3])


def test_needs_three_matching_measurements():
    with pytest.raises(ValueError, match="three"):
        growth_class([1_000, 2_000], [5, 10])
    with pytest.raises(ValueError, match="three"):
        growth_class([1_000, 2_000, 4_000], [5, 10])


def test_steps_must_be_positive():
    with pytest.raises(ValueError, match="positive"):
        growth_class(SIZES, [0, 1, 2, 4])
