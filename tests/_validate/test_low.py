import pytest
from pytest_issues import raises

from logset._validate import low as _validate


class TestBoolean:
    @pytest.mark.parametrize(
        "input, expected",
        (
            (True, True),
            (False, False),
            (None, False),
            (123, True),
        ),
    )
    def test_valid(_, input, expected):
        output = _validate.boolean(input, "test")
        assert output is expected

    @raises(TypeError, "Could not convert `test` to bool")
    def test_invalid(_, fails_bool):
        _validate.boolean(fails_bool, "test")


class TestPositiveInteger:
    @pytest.mark.parametrize("input", (1, 2, 50, 100, 1234567890))
    def test_valid(_, input):
        output = _validate.positive_integer(input, "test")
        assert output == input

    @raises(TypeError, "`test` must be an int")
    @pytest.mark.parametrize("input", (1.0, "1"))
    def test_not_int(_, input):
        _validate.positive_integer(input, "test")

    @raises(ValueError, "`test` must be >= 0")
    @pytest.mark.parametrize("input", (0, -1, -123456789))
    def test_not_positive(_, input):
        _validate.positive_integer(input, "test")
