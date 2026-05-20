import logging
from logging import FileHandler, Formatter
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler

import pytest
from pytest_issues import raises

from logset._api import file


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


class TestDebug:
    def test_file(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.debug.file")
        output = file.debug(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_rotating(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.debug.rotating")
        output = file.debug(logger.name, log_path, rotate_bytes=50000, backup_count=1)

        assert isinstance(output, RotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.maxBytes == 50000
        assert output.backupCount == 1
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_timed(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.debug.timed")
        output = file.debug(
            logger.name, log_path, rotate_when="D", rotate_interval=1, backup_count=1
        )

        assert isinstance(output, TimedRotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.when == "D"
        assert output.interval == 86400
        assert output.backupCount == 1
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.debug.explicit-format")
        output = file.debug(logger.name, log_path, "%(asctime)s - %(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.debug.inherit-format")
        output = file.debug(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_fallback_format(_, base_logger, log_path):
        logger = base_logger("test.logset.api.file.debug.fallback-format")
        output = file.debug(
            logger.name, log_path, fallback_format="%(asctime)s - %(message)s"
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.DEBUG

        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_no_clear(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.debug.no-clear")
        output = file.debug(logger.name, log_path, clear_existing=False)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == prex + [output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_propagate(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.debug.propagate")
        output = file.debug(logger.name, log_path, propagate=True)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is True

    def test_make_parents(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.debug.make-parents")
        log_path = nested_log_path
        assert not log_path.parent.exists()
        output = file.debug(logger.name, log_path, make_parents=True)
        assert log_path.parent.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.DEBUG

        assert logger.level == logging.DEBUG

    @raises(FileNotFoundError, "The log file parent directory does not exist")
    def test_missing_parent(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.debug.missing-parents")
        file.debug(logger.name, nested_log_path, make_parents=False)

    def test_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.debug.delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.debug(logger.name, log_path, delay=True, make_parents=True)
        assert not log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.DEBUG

        assert logger.level == logging.DEBUG

    def test_no_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.debug.no-delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.debug(logger.name, log_path, delay=False, make_parents=True)
        assert log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.DEBUG

        assert logger.level == logging.DEBUG


class TestInfo:
    def test_file(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.info.file")
        output = file.info(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_rotating(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.info.rotating")
        output = file.info(logger.name, log_path, rotate_bytes=50000, backup_count=1)

        assert isinstance(output, RotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.maxBytes == 50000
        assert output.backupCount == 1
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_timed(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.info.timed")
        output = file.info(
            logger.name, log_path, rotate_when="D", rotate_interval=1, backup_count=1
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

    def test_explicit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.info.explicit-format")
        output = file.info(logger.name, log_path, "%(asctime)s - %(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.info.inherit-format")
        output = file.info(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger, log_path):
        logger = base_logger("test.logset.api.file.info.fallback-format")
        output = file.info(
            logger.name, log_path, fallback_format="%(asctime)s - %(message)s"
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.INFO

        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.info.no-clear")
        output = file.info(logger.name, log_path, clear_existing=False)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_propagate(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.info.propagate")
        output = file.info(logger.name, log_path, propagate=True)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True

    def test_make_parents(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.info.make-parents")
        log_path = nested_log_path
        assert not log_path.parent.exists()
        output = file.info(logger.name, log_path, make_parents=True)
        assert log_path.parent.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.INFO

        assert logger.level == logging.INFO

    @raises(FileNotFoundError, "The log file parent directory does not exist")
    def test_missing_parent(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.info.missing-parents")
        file.info(logger.name, nested_log_path, make_parents=False)

    def test_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.info.delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.info(logger.name, log_path, delay=True, make_parents=True)
        assert not log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.INFO

        assert logger.level == logging.INFO

    def test_no_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.info.no-delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.info(logger.name, log_path, delay=False, make_parents=True)
        assert log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.INFO

        assert logger.level == logging.INFO


class TestWarning:
    def test_file(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.warning.file")
        output = file.warning(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_rotating(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.warning.rotating")
        output = file.warning(logger.name, log_path, rotate_bytes=50000, backup_count=1)

        assert isinstance(output, RotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.maxBytes == 50000
        assert output.backupCount == 1
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_timed(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.warning.timed")
        output = file.warning(
            logger.name, log_path, rotate_when="D", rotate_interval=1, backup_count=1
        )

        assert isinstance(output, TimedRotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.when == "D"
        assert output.interval == 86400
        assert output.backupCount == 1
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.warning.explicit-format")
        output = file.warning(logger.name, log_path, "%(asctime)s - %(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.warning.inherit-format")
        output = file.warning(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger, log_path):
        logger = base_logger("test.logset.api.file.warning.fallback-format")
        output = file.warning(
            logger.name, log_path, fallback_format="%(asctime)s - %(message)s"
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.WARNING

        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.warning.no-clear")
        output = file.warning(logger.name, log_path, clear_existing=False)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_propagate(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.warning.propagate")
        output = file.warning(logger.name, log_path, propagate=True)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True

    def test_make_parents(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.warning.make-parents")
        log_path = nested_log_path
        assert not log_path.parent.exists()
        output = file.warning(logger.name, log_path, make_parents=True)
        assert log_path.parent.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.WARNING

        assert logger.level == logging.INFO

    @raises(FileNotFoundError, "The log file parent directory does not exist")
    def test_missing_parent(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.warning.missing-parents")
        file.warning(logger.name, nested_log_path, make_parents=False)

    def test_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.warning.delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.warning(logger.name, log_path, delay=True, make_parents=True)
        assert not log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.WARNING

        assert logger.level == logging.INFO

    def test_no_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.warning.no-delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.warning(logger.name, log_path, delay=False, make_parents=True)
        assert log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.WARNING

        assert logger.level == logging.INFO


class TestError:
    def test_file(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.error.file")
        output = file.error(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_rotating(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.error.rotating")
        output = file.error(logger.name, log_path, rotate_bytes=50000, backup_count=1)

        assert isinstance(output, RotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.maxBytes == 50000
        assert output.backupCount == 1
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_timed(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.error.timed")
        output = file.error(
            logger.name, log_path, rotate_when="D", rotate_interval=1, backup_count=1
        )

        assert isinstance(output, TimedRotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.when == "D"
        assert output.interval == 86400
        assert output.backupCount == 1
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.error.explicit-format")
        output = file.error(logger.name, log_path, "%(asctime)s - %(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.error.inherit-format")
        output = file.error(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger, log_path):
        logger = base_logger("test.logset.api.file.error.fallback-format")
        output = file.error(
            logger.name, log_path, fallback_format="%(asctime)s - %(message)s"
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.ERROR

        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.error.no-clear")
        output = file.error(logger.name, log_path, clear_existing=False)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.ERROR

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_propagate(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.error.propagate")
        output = file.error(logger.name, log_path, propagate=True)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True

    def test_make_parents(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.error.make-parents")
        log_path = nested_log_path
        assert not log_path.parent.exists()
        output = file.error(logger.name, log_path, make_parents=True)
        assert log_path.parent.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.ERROR

        assert logger.level == logging.INFO

    @raises(FileNotFoundError, "The log file parent directory does not exist")
    def test_missing_parent(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.error.missing-parents")
        file.error(logger.name, nested_log_path, make_parents=False)

    def test_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.error.delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.error(logger.name, log_path, delay=True, make_parents=True)
        assert not log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.ERROR

        assert logger.level == logging.INFO

    def test_no_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.error.no-delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.error(logger.name, log_path, delay=False, make_parents=True)
        assert log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.ERROR

        assert logger.level == logging.INFO


class TestCritical:
    def test_file(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.critical.file")
        output = file.critical(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_rotating(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.critical.rotating")
        output = file.critical(
            logger.name, log_path, rotate_bytes=50000, backup_count=1
        )

        assert isinstance(output, RotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.maxBytes == 50000
        assert output.backupCount == 1
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_timed(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.critical.timed")
        output = file.critical(
            logger.name, log_path, rotate_when="D", rotate_interval=1, backup_count=1
        )

        assert isinstance(output, TimedRotatingFileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.when == "D"
        assert output.interval == 86400
        assert output.backupCount == 1
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.critical.explicit-format")
        output = file.critical(logger.name, log_path, "%(asctime)s - %(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.critical.inherit-format")
        output = file.critical(logger.name, log_path)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger, log_path):
        logger = base_logger("test.logset.api.file.critical.fallback-format")
        output = file.critical(
            logger.name, log_path, fallback_format="%(asctime)s - %(message)s"
        )

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.CRITICAL

        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.critical.no-clear")
        output = file.critical(logger.name, log_path, clear_existing=False)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.CRITICAL

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_propagate(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.critical.propagate")
        output = file.critical(logger.name, log_path, propagate=True)

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is prex[1].formatter
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], prex[4], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True

    def test_make_parents(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.critical.make-parents")
        log_path = nested_log_path
        assert not log_path.parent.exists()
        output = file.critical(logger.name, log_path, make_parents=True)
        assert log_path.parent.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.CRITICAL

        assert logger.level == logging.INFO

    @raises(FileNotFoundError, "The log file parent directory does not exist")
    def test_missing_parent(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.critical.missing-parents")
        file.critical(logger.name, nested_log_path, make_parents=False)

    def test_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.critical.delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.critical(logger.name, log_path, delay=True, make_parents=True)
        assert not log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.CRITICAL

        assert logger.level == logging.INFO

    def test_no_delay(_, logger, nested_log_path):
        logger = logger("test.logset.api.file.critical.no-delay")
        log_path = nested_log_path
        assert not log_path.exists()
        output = file.critical(logger.name, log_path, delay=False, make_parents=True)
        assert log_path.exists()

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.level == logging.CRITICAL

        assert logger.level == logging.INFO
