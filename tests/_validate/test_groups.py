from logging import Formatter, Logger
from pathlib import Path

from pytest_issues import raises

import logset._validate.groups as _validate


class TestBase:
    def test_valid(_):
        logger, format, clear_existing, propagate = _validate.base(
            "test", "%(message)s", True, True
        )
        assert isinstance(logger, Logger)
        assert logger.name == "test"
        assert isinstance(format, Formatter)
        assert format._fmt == "%(message)s"
        assert clear_existing is True
        assert propagate is True

    @raises(TypeError, "`logger` must be a string or logging.Logger object")
    def test_invalid_logger(_):
        _validate.base(1, None, True, True)

    @raises(TypeError, "`format` must be a string or logging.Formatter object")
    def test_invalid_format(_):
        _validate.base("test", 5, True, True)

    @raises(TypeError, "Could not convert `clear_existing` to bool")
    def test_invalid_clear_existing(_, fails_bool):
        _validate.base("test", None, fails_bool, True)

    @raises(TypeError, "Could not convert `propagate` to bool")
    def test_invalid_propagate(_, fails_bool):
        _validate.base("test", None, True, fails_bool)


class TestFileBase:
    def test_valid(_):
        logger, path, format, clear_existing, propagate = _validate.file_base(
            "test", "test.log", None, True, True
        )
        assert isinstance(logger, Logger)
        assert logger.name == "test"
        assert isinstance(path, Path)
        assert path == Path.cwd() / "test.log"
        assert format is None
        assert clear_existing is True
        assert propagate is True

    @raises(TypeError, "Could not convert `path` to a resolved pathlib.Path object")
    def test_invalid_path(_):
        _validate.file_base("test", 5, None, True, True)

    @raises(TypeError, "`logger` must be a string or logging.Logger object")
    def test_invalid_base(_):
        _validate.file_base(1, "test.log", None, True, True)


class TestRotation:
    def test_no_rotation(_):
        output = _validate.rotation(None, None, 1, 1)
        assert output == (None, None, None, None)

    @raises(
        ValueError,
        "You cannot set both `rotate_bytes` and `rotate_when` at the same time",
    )
    def test_multiple_types(_):
        _validate.rotation(50000, "D", 1, 1)

    def test_size_valid(_):
        output = _validate.rotation(50000, None, 1, 1)
        assert output == (50000, None, None, 1)

    @raises(ValueError, "`rotate_bytes` must be >= 0")
    def test_size_invalid(_):
        _validate.rotation(0, None, None, 1)

    @raises(ValueError, "`backup_count` must be >= 0")
    def test_size_invalid_backup(_):
        _validate.rotation(50000, None, None, 0)

    def test_timed_valid(_):
        output = _validate.rotation(None, "D", 1, 2)
        assert output == (None, "D", 1, 2)

    @raises(TypeError, "`rotate_when` must be a string")
    def test_timed_invalid_when(_):
        _validate.rotation(None, 5, 1, 1)

    @raises(ValueError, "`rotate_interval` must be >= 0")
    def test_timed_invalid_interval(_):
        _validate.rotation(None, "D", 0, 1)

    @raises(ValueError, "`backup_count` must be >= 0")
    def test_timed_invalid_backup(_):
        _validate.rotation(None, "D", 1, 0)
