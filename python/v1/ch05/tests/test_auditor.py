from auditor import audit
from model_io import load_model


def test_sample_model_audit():
    issues = audit(load_model("models/small_office.json"))
    assert issues == [
        ("#7", "invalid_element", "missing id"),
        ("D1", "check_door_width", "Width 850 below 900"),
        ("D3", "check_door_width", "missing Width"),
        ("D3", "check_storey", "no storey"),
        ("W2", "check_fire_rating", "missing FireRating"),
    ]
