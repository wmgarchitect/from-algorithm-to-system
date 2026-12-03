"""Acceptance tests for the chapter 2.1 task. Do not change them."""

import copy

from task import layer_usage, rare_layers

PROJECT = {
    "plan.dxf": ["A-WALL", "A-DOOR"],
    "sec.dxf": ["A-WALL", "a-wall"],
}


def test_counts_files_per_layer():
    assert layer_usage(PROJECT) == {
        "A-WALL": 2,
        "A-DOOR": 1,
        "a-wall": 1,
    }


def test_rare_layers_are_sorted():
    assert rare_layers(layer_usage(PROJECT)) == ["A-DOOR", "a-wall"]


def test_a_layer_repeated_in_one_file_counts_once():
    files = {"plan.dxf": ["A-WALL", "A-WALL", "A-WALL"]}
    assert layer_usage(files) == {"A-WALL": 1}


def test_repeats_do_not_hide_a_rare_layer():
    files = {
        "plan.dxf": ["A-GLAZ", "A-GLAZ", "A-WALL"],
        "sec.dxf": ["A-WALL"],
    }
    assert rare_layers(layer_usage(files)) == ["A-GLAZ"]


def test_no_files():
    assert layer_usage({}) == {}
    assert rare_layers({}) == []


def test_a_file_without_layers_changes_nothing():
    files = dict(PROJECT, **{"empty.dxf": []})
    assert layer_usage(files) == layer_usage(PROJECT)


def test_a_layer_in_every_file_is_not_rare():
    files = {f"f{n}.dxf": ["A-WALL", f"X-{n}"] for n in range(5)}
    usage = layer_usage(files)
    assert usage["A-WALL"] == 5
    assert "A-WALL" not in rare_layers(usage)


def test_rare_layers_reads_only_counts_of_one():
    usage = {"B": 1, "A": 3, "C": 1, "D": 2}
    assert rare_layers(usage) == ["B", "C"]


def test_input_is_not_changed():
    before = copy.deepcopy(PROJECT)
    layer_usage(PROJECT)
    assert PROJECT == before


def test_many_files_count_correctly():
    files = {
        f"sheet-{n:03d}.dxf": ["A-WALL", "A-DOOR"] for n in range(500)
    }
    files["sheet-999.dxf"] = ["A-WALL", "Z-TEMP"]
    usage = layer_usage(files)
    assert (usage["A-WALL"], usage["A-DOOR"], usage["Z-TEMP"]) == (
        501,
        500,
        1,
    )
