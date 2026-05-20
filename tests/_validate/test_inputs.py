from logging import Formatter, Logger, getLogger
from pathlib import Path

import pytest
from pytest_issues import raises

import logset._validate.inputs as _validate


class TestBackupCount:
    def test_valid(_):
        output = _validate.backup_count(1)
        assert output == 1

    @raises(ValueError, "`backup_count` must be >= 0")
    def test_invalid(_):
        _validate.backup_count(0)


class TestClearExisting:
    def test_valid(_):
        output = _validate.clear_existing(True)
        assert output is True

    @raises(TypeError, "Could not convert `clear_existing` to bool")
    def test_invalid(_, fails_bool):
        _validate.clear_existing(fails_bool)


class TestDelay:
    def test_valid(_):
        output = _validate.delay(True)
        assert output is True

    @raises(TypeError, "Could not convert `delay` to bool")
    def test_invalid(_, fails_bool):
        _validate.delay(fails_bool)


class TestFormat:
    def test_formatter(_):
        formatter = Formatter("%(asctime)s")
        output = _validate.format(formatter, "test format")
        assert output is formatter

    @raises(ValueError, "Could not convert `test format` string to logging.Formatter")
    def test_string_invalid(_):
        _validate.format("%(a", "test format")

    def test_string_valid(_):
        input = "%(asctime)s - %(message)s"
        output = _validate.format(input, "test format")
        assert isinstance(output, Formatter)
        assert output._fmt == input

    @raises(TypeError, "`test format` must be a string or logging.Formatter object")
    @pytest.mark.parametrize("input", (5, None))
    def test_invalid_type(_, input):
        _validate.format(input, "test format")


class TestLogger:
    def test_logger(_):
        logger = getLogger("logtest")
        output = _validate.logger(logger)
        assert output is logger

    def test_string(_):
        output = _validate.logger("logtest")
        assert isinstance(output, Logger)
        assert output.name == "logtest"

    @raises(TypeError, "`logger` must be a string or logging.Logger object")
    def test_invalid(_):
        _validate.logger(5)


class TestMakeParents:
    def test_valid(_):
        output = _validate.make_parents(True)
        assert output is True

    @raises(TypeError, "Could not convert `make_parents` to bool")
    def test_invalid(_, fails_bool):
        _validate.make_parents(fails_bool)


class TestPath:
    def test_path(_):
        path = Path.cwd() / "test.log"
        output = _validate.path(path)
        assert output == path

    def test_pathlike(_):
        output = _validate.path("test.log")
        assert output == Path.cwd() / "test.log"

    @raises(TypeError, "Could not convert `path` to a resolved pathlib.Path object")
    def test_not_path(_):
        _validate.path(5)

    def test_not_exists(_, tmp_path):
        path = tmp_path / "test.log"
        assert not path.exists()
        output = _validate.path(path)
        assert output == path

    def test_exists_file(_, tmp_path):
        path = tmp_path / "test.log"
        path.write_text("Some log file")
        assert path.exists()
        output = _validate.path(path)
        assert output == path

    @raises(ValueError, "`path` must be the path to a file")
    def test_exists_not_file(_, tmp_path):
        folder = tmp_path / "folder"
        folder.mkdir()
        assert folder.exists()
        _validate.path(folder)


class TestPropagate:
    def test_valid(_):
        output = _validate.propagate(True)
        assert output is True

    @raises(TypeError, "Could not convert `propagate` to bool")
    def test_invalid(_, fails_bool):
        _validate.propagate(fails_bool)


class TestRotateBytes:
    def test_valid(_):
        output = _validate.rotate_bytes(500000)
        assert output == 500000

    @raises(ValueError, "`rotate_bytes` must be >= 0")
    def test_invalid(_):
        _validate.rotate_bytes(0)


class TestRotateInterval:
    def test_valid(_):
        output = _validate.rotate_interval(1)
        assert output == 1

    @raises(ValueError, "`rotate_interval` must be >= 0")
    def test_invalid(_):
        _validate.rotate_interval(0)


class TestRotateWhen:
    @raises(TypeError, "`rotate_when` must be a string")
    def test_not_string(_):
        _validate.rotate_when(1)

    @raises(ValueError, "`rotate_when` is not a supported value")
    def test_not_supported(_):
        _validate.rotate_when("daily")

    @pytest.mark.parametrize(
        "value",
        (
            "S",
            "M",
            "H",
            "D",
            "W0",
            "W1",
            "W2",
            "W3",
            "W4",
            "W5",
            "W6",
            "midnight",
        ),
    )
    def test_supported(_, value):
        output = _validate.rotate_when(value)
        assert output == value
