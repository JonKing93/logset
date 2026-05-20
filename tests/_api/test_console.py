import logging
import sys
from logging import Formatter, StreamHandler

import pytest

from logset._api import console


@pytest.fixture
def prex(existing_console_handlers):
    "Alias for long fixture name"
    return existing_console_handlers


@pytest.fixture
def logger(base_logger, existing_console_handlers):
    def logger(name):
        logger = base_logger(name)
        for handler in existing_console_handlers:
            logger.addHandler(handler)
        return logger

    return logger


class TestDebug:
    def test(_, logger, prex):
        logger = logger("test.logset.api.console.debug.test")
        output = console.debug(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex):
        logger = logger("test.logset.api.console.debug.explicit-format")
        output = console.debug(logger.name, "%(asctime)s - %(message)s")

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex):
        logger = logger("test.logset.api.console.debug.inherit-format")
        output = console.debug(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_fallback_format(_, base_logger):
        logger = base_logger("test.logset.api.console.debug.fallback-format")
        output = console.debug(logger.name, fallback_format="%(asctime)s - %(message)s")

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.DEBUG

        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_no_clear(_, logger, prex):
        logger = logger("test.logset.api.console.debug.no-clear")
        output = console.debug(logger.name, clear_existing=False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == prex + [output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_no_propagate(_, logger, prex):
        logger = logger("test.logset.api.console.debug.propagate")
        output = console.debug(logger.name, propagate=True)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.DEBUG

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is True


class TestInfo:
    def test(_, logger, prex):
        logger = logger("test.logset.api.console.info.test")
        output = console.info(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex):
        logger = logger("test.logset.api.console.info.explicit-format")
        output = console.info(logger.name, "%(asctime)s - %(message)s")

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex):
        logger = logger("test.logset.api.console.info.inherit-format")
        output = console.info(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger):
        logger = base_logger("test.logset.api.console.info.fallback-format")
        output = console.info(logger.name, fallback_format="%(asctime)s - %(message)s")

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.INFO

        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear(_, logger, prex):
        logger = logger("test.logset.api.console.info.no-clear")
        output = console.info(logger.name, clear_existing=False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_propagate(_, logger, prex):
        logger = logger("test.logset.api.console.info.propagate")
        output = console.info(logger.name, propagate=True)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True


class TestWarning:
    def test(_, logger, prex):
        logger = logger("test.logset.api.console.warning.test")
        output = console.warning(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex):
        logger = logger("test.logset.api.console.warning.explicit-format")
        output = console.warning(logger.name, "%(asctime)s - %(message)s")

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex):
        logger = logger("test.logset.api.console.warning.inherit-format")
        output = console.warning(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger):
        logger = base_logger("test.logset.api.console.warning.fallback-format")
        output = console.warning(
            logger.name, fallback_format="%(asctime)s - %(message)s"
        )

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.WARNING

        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear(_, logger, prex):
        logger = logger("test.logset.api.console.warning.no-clear")
        output = console.warning(logger.name, clear_existing=False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_propagate(_, logger, prex):
        logger = logger("test.logset.api.console.warning.propagate")
        output = console.warning(logger.name, propagate=True)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.WARNING

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True


class TestError:
    def test(_, logger, prex):
        logger = logger("test.logset.api.console.error.test")
        output = console.error(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex):
        logger = logger("test.logset.api.console.error.explicit-format")
        output = console.error(logger.name, "%(asctime)s - %(message)s")

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex):
        logger = logger("test.logset.api.console.error.inherit-format")
        output = console.error(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger):
        logger = base_logger("test.logset.api.console.error.fallback-format")
        output = console.error(logger.name, fallback_format="%(asctime)s - %(message)s")

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.ERROR

        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear(_, logger, prex):
        logger = logger("test.logset.api.console.error.no-clear")
        output = console.error(logger.name, clear_existing=False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.ERROR

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_propagate(_, logger, prex):
        logger = logger("test.logset.api.console.error.propagate")
        output = console.error(logger.name, propagate=True)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.ERROR

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True


class TestCritical:
    def test(_, logger, prex):
        logger = logger("test.logset.api.console.critical.test")
        output = console.critical(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_explicit_format(_, logger, prex):
        logger = logger("test.logset.api.console.critical.explicit-format")
        output = console.critical(logger.name, "%(asctime)s - %(message)s")

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex):
        logger = logger("test.logset.api.console.critical.inherit-format")
        output = console.critical(logger.name)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger):
        logger = base_logger("test.logset.api.console.critical.fallback-format")
        output = console.critical(
            logger.name, fallback_format="%(asctime)s - %(message)s"
        )

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(asctime)s - %(message)s"

        assert output.level == logging.CRITICAL

        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear(_, logger, prex):
        logger = logger("test.logset.api.console.critical.no-clear")
        output = console.critical(logger.name, clear_existing=False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.CRITICAL

        assert logger.handlers == prex + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_propagate(_, logger, prex):
        logger = logger("test.logset.api.console.critical.propagate")
        output = console.critical(logger.name, propagate=True)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.CRITICAL

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is True
