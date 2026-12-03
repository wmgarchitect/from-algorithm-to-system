"""Acceptance tests for the chapter 2.4 task. Do not change them."""

import math
import random

import pytest

from task import count_between, lower_bound, upper_bound

LEVELS = [-3.2, 0.0, 3.6, 3.6, 3.6, 7.2, 10.8]


class Counted:
    """A read-only sequence that counts how often it is indexed."""

    def __init__(self, data):
        self.data, self.reads = list(data), 0

    def __len__(self):
        return len(self.data)

    def __getitem__(self, i):
        self.reads += 1
        return self.data[i]

    def __iter__(self):
        raise AssertionError("do not scan the sequence")


def test_lower_bound_finds_the_first_copy():
    assert lower_bound(LEVELS, 3.6) == 2


def test_upper_bound_finds_the_position_after_the_last_copy():
    assert upper_bound(LEVELS, 3.6) == 5


def test_bounds_of_an_absent_value_are_its_insertion_point():
    assert lower_bound(LEVELS, 5.0) == upper_bound(LEVELS, 5.0) == 5


@pytest.mark.parametrize(
    ("x", "lower", "upper"),
    [(-10.0, 0, 0), (-3.2, 0, 1), (10.8, 6, 7), (99.0, 7, 7)],
)
def test_bounds_at_the_ends(x, lower, upper):
    assert (lower_bound(LEVELS, x), upper_bound(LEVELS, x)) == (
        lower,
        upper,
    )


def test_empty_sequence():
    assert lower_bound([], 1.0) == upper_bound([], 1.0) == 0
    assert count_between([], 0.0, 1.0) == 0


def test_count_between_includes_both_ends():
    assert count_between(LEVELS, 0.0, 7.2) == 5
    assert count_between(LEVELS, 3.6, 3.6) == 3
    assert count_between(LEVELS, 4.0, 7.0) == 0


def test_an_empty_range_counts_zero():
    assert count_between(LEVELS, 7.2, 0.0) == 0


def test_matches_a_scan_on_random_data():
    rng = random.Random(7)
    data = sorted(rng.randint(0, 50) for _ in range(300))
    for x in range(-2, 53):
        assert lower_bound(data, x) == sum(v < x for v in data)
        assert upper_bound(data, x) == sum(v <= x for v in data)


def test_reads_grow_logarithmically():
    n = 100_000
    seq = Counted(range(0, 2 * n, 2))
    count_between(seq, 1_000, 150_001)
    limit = 2 * (math.ceil(math.log2(n)) + 2)
    assert seq.reads <= limit
