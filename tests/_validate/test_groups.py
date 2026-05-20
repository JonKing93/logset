from logging import Formatter, Logger
from pathlib import Path

from pytest_issues import raises

import logset._validate.groups as _validate


class TestBase:
    def test_valid(_):
        logger, format, fallback_format, clear_existing, propagate = _validate.base(
            "test", "%(asctime)s - %(message)s", "%(message)s", True, True
        )
        assert isinstance(logger, Logger)
        assert logger.name == "test"
        assert isinstance(format, Formatter)
        assert format._fmt == "%(asctime)s - %(message)s"
        assert isinstance(fallback_format, Formatter)
        assert fallback_format._fmt == "%(message)s"
        assert clear_existing is True
        assert propagate is True

    def test_valid_format_none(_):
        logger, format, fallback_format, clear_existing, propagate = _validate.base(
            "test", None, "%(message)s", True, True
        )
        assert isinstance(logger, Logger)
        assert logger.name == "test"
        assert format is None
        assert isinstance(fallback_format, Formatter)
        assert fallback_format._fmt == "%(message)s"
        assert clear_existing is True
        assert propagate is True

    @raises(TypeError, "`logger` must be a string or logging.Logger object")
    def test_invalid_logger(_):
        _validate.base(1, None, "%(message)s", True, True)

    @raises(TypeError, "`format` must be a string or logging.Formatter object")
    def test_invalid_format(_):
        _validate.base("test", 5, "%(message)s", True, True)

    @raises(TypeError, "`fallback_format` must be a string or logging.Formatter object")
    def test_invalid_fallback_format(_):
        _validate.base("test", None, None, True, True)

    @raises(TypeError, "Could not convert `clear_existing` to bool")
    def test_invalid_clear_existing(_, fails_bool):
        _validate.base("test", None, "%(message)s", fails_bool, True)

    @raises(TypeError, "Could not convert `propagate` to bool")
    def test_invalid_propagate(_, fails_bool):
        _validate.base("test", None, "%(message)s", True, fails_bool)


class TestFileBase:
    def test_valid(_):
        (
            logger,
            path,
            format,
            fallback_format,
            make_parents,
            delay,
            clear_existing,
            propagate,
        ) = _validate.file_base(
            "test", "test.log", None, "%(message)s", False, False, True, True
        )
        assert isinstance(logger, Logger)
        assert logger.name == "test"
        assert isinstance(path, Path)
        assert path == Path.cwd() / "test.log"
        assert format is None
        assert isinstance(fallback_format, Formatter)
        assert fallback_format._fmt == "%(message)s"
        assert make_parents is False
        assert delay is False
        assert clear_existing is True
        assert propagate is True

    @raises(TypeError, "Could not convert `path` to a resolved pathlib.Path object")
    def test_invalid_path(_):
        _validate.file_base("test", 5, None, "%(message)s", False, False, True, True)

    @raises(TypeError, "`logger` must be a string or logging.Logger object")
    def test_invalid_base(_):
        _validate.file_base(
            1, "test.log", None, "%(message)s", False, False, True, True
        )

    @raises(TypeError, "Could not convert `make_parents` to bool")
    def test_invalid_make_parents(_, fails_bool):
        _validate.file_base(
            "test", "test.log", None, "%(message)s", fails_bool, False, True, True
        )

    @raises(TypeError, "Could not convert `delay` to bool")
    def test_invalid_delay(_, fails_bool):
        _validate.file_base(
            "test", "test.log", None, "%(message)s", False, fails_bool, True, True
        )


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
