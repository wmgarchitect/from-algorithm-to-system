import copy

from auditor import audit, check_fire_rating, normalize

MODEL = [
    {"id": "W1", "type": "IfcWall", "storey": " l01",
     "pset": {"FireRating": "REI60"}},
    {"id": "W2", "type": "IfcWall", "storey": "L01", "pset": {}},
    {"id": "D1", "type": "IfcDoor", "storey": "l02 ",
     "pset": {"FireRating": ""}},
    {"id": "C1", "type": "IfcColumn", "storey": "L01"},
]


def test_audit_finds_missing_ratings():
    assert audit(MODEL) == ["W2: missing FireRating",
                            "D1: missing FireRating"]


def test_audit_leaves_the_model_untouched():
    before = copy.deepcopy(MODEL)
    audit(MODEL)
    assert MODEL == before


def test_normalize_returns_new_objects():
    result = normalize(MODEL)
    assert result[0]["storey"] == "L01"
    assert result is not MODEL
    assert result[0] is not MODEL[0]
    assert result[0]["pset"] is not MODEL[0]["pset"]


def test_columns_are_not_checked():
    assert check_fire_rating(MODEL[3]) is None
