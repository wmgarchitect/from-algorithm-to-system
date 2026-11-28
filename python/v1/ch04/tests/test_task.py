"""Acceptance tests for the chapter 1.4 task. Do not change them."""
import pytest

from task import LengthError, parse_length_mm


def test_numbers_are_millimetres():
    assert parse_length_mm(850) == 850
    assert parse_length_mm(850.0) == 850
    assert parse_length_mm(899.6) == 900


def test_plain_text_numbers():
    assert parse_length_mm("850") == 850
    assert parse_length_mm(" 900 ") == 900
    assert parse_length_mm("1200.4") == 1200


def test_units_are_converted():
    assert parse_length_mm("850 mm") == 850
    assert parse_length_mm("85 cm") == 850
    assert parse_length_mm("0.85 m") == 850
    assert parse_length_mm("0.85m") == 850
    assert parse_length_mm("850MM") == 850


@pytest.mark.parametrize("value", [
    "", "   ", "wide", "85O", "850 ft", "1,200", "0,85 m", None, [850]])
def test_unreadable_values_raise_length_error(value):
    with pytest.raises(LengthError) as info:
        parse_length_mm(value)
    assert repr(value) in str(info.value)


@pytest.mark.parametrize("value", [0, -850, "0 mm", "-0.85 m"])
def test_lengths_must_be_positive(value):
    with pytest.raises(LengthError, match="positive"):
        parse_length_mm(value)


@pytest.mark.parametrize("value", [True, False])
def test_booleans_are_not_lengths(value):
    with pytest.raises(LengthError):
        parse_length_mm(value)


def test_length_error_is_a_value_error():
    with pytest.raises(ValueError):
        parse_length_mm("wide")


def test_the_original_error_is_kept_as_the_cause():
    with pytest.raises(LengthError) as info:
        parse_length_mm("85O")
    assert isinstance(info.value.__cause__, ValueError)
