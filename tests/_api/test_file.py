import logging
from logging import FileHandler
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler

import pytest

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

    def test_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.debug.format")
        output = file.debug(logger.name, log_path, "%(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], prex[4], output]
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

    def test_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.info.format")
        output = file.info(logger.name, log_path, "%(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], prex[4], output]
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

    def test_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.warning.format")
        output = file.warning(logger.name, log_path, "%(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], prex[4], output]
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

    def test_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.error.format")
        output = file.error(logger.name, log_path, "%(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], prex[4], output]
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

    def test_format(_, logger, prex, log_path):
        logger = logger("test.logset.api.file.critical.format")
        output = file.critical(logger.name, log_path, "%(message)s")

        assert isinstance(output, FileHandler)
        assert output.baseFilename == str(log_path)
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], prex[4], output]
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
