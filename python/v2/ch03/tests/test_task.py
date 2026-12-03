"""Acceptance tests for the chapter 2.3 task. Do not change them."""

import pytest

from task import GrowArray


def filled(n, capacity=1):
    arr = GrowArray(capacity)
    for i in range(n):
        arr.append(f"P-{i:02d}")
    return arr


def test_append_keeps_order():
    assert list(filled(5)) == ["P-00", "P-01", "P-02", "P-03", "P-04"]


def test_capacity_doubles_when_full():
    arr = GrowArray()
    caps = []
    for i in range(9):
        arr.append(i)
        caps.append(arr.capacity())
    assert caps == [1, 2, 4, 4, 8, 8, 8, 8, 16]


def test_initial_capacity_is_respected():
    arr = filled(10, capacity=16)
    assert (len(arr), arr.capacity()) == (10, 16)
    with pytest.raises(ValueError):
        GrowArray(0)


def test_insert_at_front_middle_and_end():
    arr = filled(3)
    arr.insert(0, "A")
    arr.insert(2, "B")
    arr.insert(len(arr), "C")
    assert list(arr) == ["A", "P-00", "B", "P-01", "P-02", "C"]


def test_insert_beyond_the_end_is_refused():
    arr = filled(3)
    with pytest.raises(IndexError):
        arr.insert(4, "X")
    with pytest.raises(IndexError):
        arr.insert(-1, "X")


def test_pop_returns_the_last_by_default():
    arr = filled(3)
    assert arr.pop() == "P-02"
    assert list(arr) == ["P-00", "P-01"]


def test_pop_from_the_front_keeps_order():
    arr = filled(4)
    assert arr.pop(0) == "P-00"
    assert list(arr) == ["P-01", "P-02", "P-03"]


def test_negative_indices_count_from_the_end():
    arr = filled(4)
    assert arr[-1] == "P-03"
    assert arr.pop(-2) == "P-02"
    assert list(arr) == ["P-00", "P-01", "P-03"]


def test_out_of_range_is_an_index_error():
    arr = filled(2)
    with pytest.raises(IndexError):
        arr[2]
    with pytest.raises(IndexError):
        arr.pop(5)
    with pytest.raises(IndexError):
        GrowArray().pop()


def test_shrinks_by_half_at_one_quarter():
    arr = filled(16)
    assert arr.capacity() == 16
    for _ in range(12):
        arr.pop()
    assert (len(arr), arr.capacity()) == (4, 8)
    arr.pop()
    arr.pop()
    assert (len(arr), arr.capacity()) == (2, 4)


def test_no_move_back_and_forth_at_the_boundary():
    arr = filled(16)
    arr.append("X")
    assert arr.capacity() == 32
    for _ in range(5):
        arr.pop()
        assert arr.capacity() == 32
        arr.append("Y")
        assert arr.capacity() == 32


def test_many_operations_stay_consistent():
    arr = GrowArray()
    model = []
    for i in range(200):
        arr.insert(i % (len(arr) + 1), i)
        model.insert(i % (len(model) + 1), i)
    for i in range(150):
        k = (i * 7) % len(model)
        assert arr.pop(k) == model.pop(k)
    assert list(arr) == model
