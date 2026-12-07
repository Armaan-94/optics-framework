import pytest

from optics_framework.common.utils import env_number

NAME = "OPTICS_TEST_ENV_NUMBER"


@pytest.mark.parametrize(("value", "expected"), [
    ("12", 12.0), (" 2.5 ", 2.5), ("0", 0.0), ("-5", 0.0),
])
def test_a_number_is_read_and_never_goes_below_zero(monkeypatch, value, expected):
    monkeypatch.setenv(NAME, value)

    assert env_number(NAME, 3.0) == expected


@pytest.mark.parametrize("value", ["", "soon", "nan", "NaN", "inf", "-inf", "Infinity", "1e999"])
def test_an_unset_or_unusable_value_gives_the_default(monkeypatch, value):
    monkeypatch.setenv(NAME, value)

    assert env_number(NAME, 3.0) == 3.0


def test_an_unset_variable_gives_the_default(monkeypatch):
    monkeypatch.delenv(NAME, raising=False)

    assert env_number(NAME, 3.0) == 3.0
