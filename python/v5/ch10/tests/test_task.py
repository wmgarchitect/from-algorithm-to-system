"""Acceptance tests for the chapter 5.10 task: outcomes, rates and
a verdict from a validated IDS document."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest
from ifctester import ids

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import clinic_full  # noqa: E402
import specs  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))
FIRE, RAMPS = "Fire doors close themselves", "Ramps state their slope"


@pytest.fixture(scope="module")
def clinic():
    return clinic_full.build()


@pytest.fixture(scope="module")
def checked(clinic):
    doc = specs.build()
    doc.validate(clinic)
    return doc


@pytest.fixture
def mended():
    """A clinic whose two real failures have been put right."""
    model = clinic_full.build()
    door = named(model, "D-06")
    for rel in door.IsDefinedBy:
        for p in rel.RelatingPropertyDefinition.HasProperties:
            if p.Name == "SelfClosing":
                p.NominalValue = model.create_entity("IfcBoolean", True)
    for proxy in model.by_type("IfcBuildingElementProxy"):
        model.remove(proxy)
    return model


def named(model, name):
    return next(
        e for e in model.by_type("IfcProduct") if e.Name == name
    )


def spec(doc, name):
    return next(s for s in doc.specifications if s.name == name)


def test_pass_and_fail(clinic, checked):
    fire = spec(checked, FIRE)
    assert task.outcome(fire, named(clinic, "D-08")) == "pass"
    assert task.outcome(fire, named(clinic, "D-06")) == "fail"


def test_not_applicable(clinic, checked):
    fire = spec(checked, FIRE)
    assert task.outcome(fire, named(clinic, "D-02")) == "n/a"
    assert task.outcome(fire, named(clinic, "EW-G1")) == "n/a"
    ramps = spec(checked, RAMPS)
    assert task.outcome(ramps, named(clinic, "D-08")) == "n/a"


def test_a_prohibited_specification(clinic, checked):
    none = spec(checked, "No proxies")
    assert task.outcome(none, named(clinic, "Object 12")) == "fail"
    assert task.outcome(none, named(clinic, "D-08")) == "n/a"


def test_rates_of_specifications_that_apply(checked):
    got = task.rates(checked)
    assert got[FIRE] == pytest.approx(2 / 3)
    assert got["Doors state whether they close themselves"] == 1.0
    assert got["Spaces state their net floor area"] == 1.0
    assert len(got) == 6


def test_rate_of_a_prohibited_specification(checked, mended):
    assert task.rates(checked)["No proxies"] == 0.0
    doc = specs.build()
    doc.validate(mended)
    assert task.rates(doc)["No proxies"] == 1.0


def test_rate_of_a_specification_that_applies_to_nothing(checked):
    assert task.rates(checked)[RAMPS] is None


def test_untested(checked):
    assert task.untested(checked) == [RAMPS]


def test_a_prohibited_specification_is_never_untested(mended):
    doc = specs.build()
    doc.validate(mended)
    assert task.untested(doc) == [RAMPS]
    assert "No proxies" not in task.untested(doc)


def test_verdict_fail(checked):
    assert task.verdict(checked) == "fail"


def test_verdict_incomplete(mended):
    doc = specs.build()
    doc.validate(mended)
    assert task.verdict(doc) == "incomplete"


def test_verdict_pass(mended):
    doc = specs.build()
    doc.specifications = [
        s for s in doc.specifications if s.name != RAMPS
    ]
    doc.validate(mended)
    assert task.verdict(doc) == "pass"
    assert task.untested(doc) == []


def test_only_a_prohibited_failure_and_an_empty_document(clinic):
    doc = ids.Ids(title="one")
    only = specs.one(doc, "No proxies", minOccurs=0, maxOccurs=0)
    only.applicability.append(
        ids.Entity(name="IFCBUILDINGELEMENTPROXY")
    )
    doc.validate(clinic)
    assert task.verdict(doc) == "fail"
    empty = ids.Ids(title="none")
    empty.validate(clinic)
    assert task.rates(empty) == {} and task.verdict(empty) == "pass"
