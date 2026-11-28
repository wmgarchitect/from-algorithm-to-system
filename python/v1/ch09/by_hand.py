"""By hand: predict which tests pass and which fail, then run."""

import pytest


def area(width: float, depth: float) -> float:
    return round(width * depth, 2)


def test_a() -> None:
    assert area(0.1, 3) == 0.3


def test_b() -> None:
    assert 0.1 * 3 == 0.3


def test_c() -> None:
    assert 0.1 * 3 == pytest.approx(0.3)


def test_d() -> None:
    with pytest.raises(ZeroDivisionError):
        print(1 / 0)


def test_e() -> None:
    with pytest.raises(ValueError):
        int("12")


@pytest.mark.parametrize("n", [0, 1, 2])
def test_f(n: int) -> None:
    assert n


if __name__ == "__main__":
    args = ["-q", "--tb=no", "-rA", "-p", "no:cacheprovider", __file__]
    raise SystemExit(pytest.main(args))
