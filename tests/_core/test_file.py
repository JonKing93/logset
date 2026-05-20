import logging
import sys
from logging import FileHandler, Formatter, StreamHandler
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler

import pytest
from pytest_issues import raises

from logset._core import file


@pytest.fixture
def prex(existing_file_handlers):
    "Alias for long fixture name"
    return existing_file_handlers


@pytest.fixture
def logger(base_logger, existing_file_handlers):
    def logger(name):
        logger = base_logger(name)
        for handler in existing_file_handlers:
            logger.addHandler(handler)
        return logger

    return logger


class TestPrepareHandler:
    def test_file(_, log_path):
        output = file._prepare_handler(log_path, None, None, None, 1, True, {})
        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)

    def test_rotating(_, log_path):
        output = file._prepare_handler(log_path, 50000, None, None, 1, True, {})
        assert isinstance(output, RotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.maxBytes == 50000
        assert output.backupCount == 1

    def test_timed(_, log_path):
        output = file._prepare_handler(log_path, None, "D", 1, 1, True, {})
        assert isinstance(output, TimedRotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.when == "D"
        assert output.interval == 86400
        assert output.backupCount == 1

    def test_creates_parent(_, nested_log_path):
        log_path = nested_log_path
        assert not log_path.parent.exists()
        output = file._prepare_handler(log_path, None, None, None, 1, False, {})
        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert log_path.parent.exists()

    def test_delayed(_, log_path):
        delay = True
        assert not log_path.exists()
        output = file._prepare_handler(log_path, None, None, None, 1, delay, {})
        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert not log_path.exists()

    def test_not_delayed(_, log_path):
        delay = False
        assert not log_path.exists()
        output = file._prepare_handler(log_path, None, None, None, 1, delay, {})
        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert log_path.exists()

    @raises(ValueError, "Failed to create a FileHandler using the given kwargs")
    def test_failed(_, log_path):
        file._prepare_handler(log_path, None, None, None, None, True, {"invalid": 123})


class TestIsExisting:
    def test_file(_, log_path):
        handler = FileHandler(log_path)
        output = file._isexisting(handler, log_path)
        assert output is True

    def test_rotating(_, log_path):
        handler = RotatingFileHandler(log_path, maxBytes=50000, backupCount=1)
        output = file._isexisting(handler, log_path)
        assert output is True

    def test_timed(_, log_path):
        handler = TimedRotatingFileHandler(
            log_path, when="D", interval=1, backupCount=1
        )
        output = file._isexisting(handler, log_path)
        assert output is True

    def test_other_handler_type(_, log_path):
        handler = StreamHandler(sys.stderr)
        output = file._isexisting(handler, log_path)
        assert output is False

    def test_other_file(_, log_path, other_log):
        handler = FileHandler(other_log)
        output = file._isexisting(handler, log_path)
        assert output is False


class TestExistingFormat:
    def test_none(_, base_logger, log_path):
        logger = base_logger("test.logset.core.file.existing-format.none")
        output = file._existing_format(logger, log_path)
        assert output is None

    def test_exists(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.existing-format.exists")
        output = file._existing_format(logger, log_path)
        assert output is prex[1].formatter


class TestRemoveExisting:
    def test(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.remove-existing.test")
        file._remove_existing(logger, log_path)
        assert logger.handlers == [prex[0], prex[4]]


class TestParseFormat:
    def test_explicit(_, logger, prex, log_path):
        logger = logger("test.logset.core.console.parse-format.explicit")
        _ = prex
        format = Formatter("%(asctime)s - %(message)s")
        fallback_format = Formatter("%(message)s")
        output = file._parse_format(logger, log_path, format, fallback_format)
        assert output is format

    def test_inherit(_, logger, prex, log_path):
        logger = logger("test.logset.core.console.parse-format.inherit")
        fallback_format = Formatter("%(message)s")
        output = file._parse_format(logger, log_path, None, fallback_format)
        assert output is prex[1].formatter

    def test_fallback(_, base_logger, log_path):
        logger = base_logger("test.logset.core.console.parse-format.fallback")
        fallback_format = Formatter("%(message)s")
        output = file._parse_format(logger, log_path, None, fallback_format)
        assert output is fallback_format


class TestFinalizeKwargs:
    def test_valid(_):
        handler_kwargs = {"existing": 0}
        file._finalize_kwargs(handler_kwargs, test=1, backupCount=2)
        assert handler_kwargs == {"existing": 0, "test": 1, "backupCount": 2}

    @raises(
        ValueError,
        'You cannot use the "maxBytes" handler kwarg',
        "because logset already sets this value",
    )
    def test_invalid(_):
        handler_kwargs = {"maxBytes": 1}
        file._finalize_kwargs(handler_kwargs, maxBytes=2)


class TestSetup:
    def test_file_base(_, base_logger, log_path):
        logger = base_logger("test.logset.core.file.setup.file-base")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_rotating_base(_, base_logger, log_path):
        logger = base_logger("test.logset.core.file.setup.rotating-base")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            50000,
            None,
            None,
            1,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, RotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.maxBytes == 50000
        assert output.backupCount == 1
        assert output.level == logging.INFO

        assert logger.handlers == [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_timed_base(_, base_logger, log_path):
        logger = base_logger("test.logset.core.file.setup.timed-base")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            "D",
            1,
            1,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, TimedRotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.when == "D"
        assert output.interval == 86400
        assert output.backupCount == 1
        assert output.level == logging.INFO

        assert logger.handlers == [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_file_prex(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.file-prex")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_rotating_prex(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.rotating-prex")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            50000,
            None,
            None,
            1,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, RotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.maxBytes == 50000
        assert output.backupCount == 1
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_timed_prex(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.timed-prex")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            "D",
            1,
            1,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, TimedRotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.when == "D"
        assert output.interval == 86400
        assert output.backupCount == 1
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    @raises(TypeError, "`format` must be a string or logging.Formatter object")
    def test_invalid_input(_, base_logger, log_path):
        logger = base_logger("test.logset.core.file.setup.invalid")
        file.setup(
            logging.INFO,
            logger,
            log_path,
            5,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

    def test_explicit_format(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.new-format")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            "%(asctime)s - %(message)s",
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.inherit-format")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger, log_path):
        logger = base_logger("test.logset.core.file.setup.no-format")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_clear_existing(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.clear")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear_existing(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.no-clear")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            False,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_higher_level(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.high-level")
        output = file.setup(
            logging.WARNING,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_lower_level(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.low-level")
        output = file.setup(
            logging.DEBUG,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            False,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_propagate(_, logger, prex, log_path):
        logger = logger("test.logset.core.file.setup.propagate")
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            True,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True

    def test_make_parents(_, logger, prex, nested_log_path):
        logger = logger("test.logset.core.file.setup.make-parents")
        make_parents = True
        log_path = nested_log_path
        assert not log_path.parent.exists()
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            make_parents,
            False,
            True,
            True,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.INFO

        assert logger.level == logging.INFO
        assert logger.propagate is True

        assert log_path.exists()

    @raises(FileNotFoundError, "The log file parent directory does not exist")
    def test_missing_parent(_, logger, nested_log_path):
        logger = logger("test.logset.core.file.setup.missing-parents")
        make_parents = False
        file.setup(
            logging.INFO,
            logger,
            nested_log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            make_parents,
            False,
            True,
            True,
        )

    @raises(ValueError, "The log file parent exists, but is not a directory")
    def test_invalid_parent(_, logger, nested_log_path):
        logger = logger("test.logset.core.file.setup.invalid-parent")
        grandparent = nested_log_path.parents[1]
        grandparent.mkdir(parents=True)
        parent = nested_log_path.parent
        parent.write_text("The parent is a file, not a directory")

        file.setup(
            logging.INFO,
            logger,
            nested_log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            False,
            False,
            True,
            True,
        )

    def test_delay(_, logger, prex, nested_log_path):
        logger = logger("test.logset.core.file.setup.delay")
        delay = True
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            True,
            delay,
            True,
            True,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.INFO

        assert logger.level == logging.INFO
        assert logger.propagate is True

        assert not log_path.exists()

    def test_no_delay(_, logger, prex, nested_log_path):
        logger = logger("test.logset.core.file.setup.no-delay")
        delay = False
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.setup(
            logging.INFO,
            logger,
            log_path,
            None,
            "%(message)s",
            None,
            None,
            None,
            None,
            True,
            delay,
            True,
            True,
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.INFO

        assert logger.level == logging.INFO
        assert logger.propagate is True

        assert log_path.exists()
