"""Acceptance tests for the chapter 5.19 task: a content-addressed
store for nested objects."""

import copy
import os
from importlib import import_module

task = import_module(os.environ.get("TASK_MODULE", "task"))
FIRE = {"name": "Fire 1000", "rating": "EI 30"}


def model():
    return {
        "name": "Clinic doors",
        "elements": [
            {"name": "D-06", "width": 1.0, "type": dict(FIRE)},
            {"name": "D-08", "width": 1.0, "type": dict(FIRE)},
            {
                "name": "D-02",
                "width": 0.9,
                "type": {"name": "Single 900"},
            },
        ],
    }


def test_digest():
    a = {"name": "D-06", "width": 1.0}
    assert task.digest(a) == task.digest({"width": 1.0, "name": "D-06"})
    assert task.digest(a) != task.digest({"name": "D-06", "width": 1.1})
    assert task.digest(a) == "8e5fecc2fcd6814c29ac8340f16a4737"


def test_a_flat_object():
    store = {}
    key = task.put(store, dict(FIRE))
    assert key == task.digest(FIRE) and store == {key: FIRE}


def test_nested_objects_are_stored_on_their_own():
    store = {}
    root = task.put(store, model())
    assert len(store) == 6  # root, three doors, two types
    assert store[root]["name"] == "Clinic doors"
    assert all(
        set(e) == {"referencedId"} for e in store[root]["elements"]
    )
    assert task.digest(FIRE) in store


def test_the_object_passed_in_is_not_changed():
    store, obj = {}, model()
    before = copy.deepcopy(obj)
    task.put(store, obj)
    assert obj == before


def test_the_same_object_twice_has_the_same_id():
    store, obj = {}, model()
    first = task.put(store, obj)
    second = task.put(store, obj)
    assert first == second and len(store) == 6
    assert task.put(store, model()) == first


def test_get_gives_the_whole_object_back():
    store = {}
    root = task.put(store, model())
    assert task.get(store, root) == model()
    assert task.get(store, task.digest(FIRE)) == FIRE


def test_shared_content_is_stored_once():
    store = {}
    task.put(store, model())
    fire = task.digest(FIRE)
    users = [
        o
        for o in store.values()
        if o.get("type") == {"referencedId": fire}
    ]
    assert len(users) == 2


def test_a_changed_door_changes_its_id_and_the_roots():
    store = {}
    v1 = task.put(store, model())
    changed = model()
    changed["elements"][0]["width"] = 1.1
    v2 = task.put(store, changed)
    assert v1 != v2 and len(store) == 8
    assert task.get(store, v1) == model()
    assert task.get(store, v2)["elements"][0]["width"] == 1.1


def test_closure():
    store = {}
    root = task.put(store, model())
    assert task.closure(store, root) == set(store)
    fire = task.digest(FIRE)
    assert task.closure(store, fire) == {fire}
    door = store[root]["elements"][0]["referencedId"]
    assert task.closure(store, door) == {door, fire}


def test_two_versions_share_most_of_their_closure():
    store = {}
    v1 = task.put(store, model())
    changed = model()
    changed["elements"][2]["width"] = 1.0
    v2 = task.put(store, changed)
    one, two = task.closure(store, v1), task.closure(store, v2)
    assert len(one & two) == 4 and len(two - one) == 2


def test_verify_a_sound_store():
    store = {}
    task.put(store, model())
    assert task.verify(store) == []


def test_verify_finds_damage():
    store = {}
    root = task.put(store, model())
    fire = task.digest(FIRE)
    store[fire]["rating"] = "EI 60"
    assert task.verify(store) == [fire]
    del store[fire]
    users = sorted(
        k
        for k, o in store.items()
        if o.get("type") == {"referencedId": fire}
    )
    assert task.verify(store) == users and root not in users
