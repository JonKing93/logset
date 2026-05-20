import logging
import sys
from logging import FileHandler, Formatter, StreamHandler

import pytest
from pytest_issues import raises

from logset._core import console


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


class TestIsConsole:
    def test_true(_):
        handler = StreamHandler(sys.stderr)
        output = console._isconsole(handler)
        assert output is True

    def test_not_stream_handler(_, tmp_path):
        handler = FileHandler(tmp_path / "test.log")
        output = console._isconsole(handler)
        assert output is False

    def test_other_stream(_):
        handler = StreamHandler(sys.stdout)
        output = console._isconsole(handler)
        assert output is False


class TestExistingFormat:
    def test_none(_, base_logger):
        logger = base_logger("test.logset.core.console.existing-format.none")
        output = console._existing_format(logger)
        assert output is None

    def test_exists(_, logger, prex):
        logger = logger("test.logset.core.console.existing-format.exists")
        output = console._existing_format(logger)
        assert output is prex[1].formatter


class TestRemoveExisting:
    def test(_, logger, prex):
        logger = logger("test.logset.core.console.remove-existing.test")
        console._remove_existing(logger)
        assert logger.handlers == [prex[0]]


class TestParseFormat:
    def test_explicit(_, logger, prex):
        logger = logger("test.logset.core.console.parse-format.explicit")
        _ = prex
        format = Formatter("%(asctime)s - %(message)s")
        fallback_format = Formatter("%(message)s")
        output = console._parse_format(logger, format, fallback_format)
        assert output is format

    def test_inherit(_, logger, prex):
        logger = logger("test.logset.core.console.parse-format.inherit")
        fallback_format = Formatter("%(message)s")
        output = console._parse_format(logger, None, fallback_format)
        assert output is prex[1].formatter

    def test_fallback(_, base_logger):
        logger = base_logger("test.logset.core.console.parse-format.fallback")
        fallback_format = Formatter("%(message)s")
        output = console._parse_format(logger, None, fallback_format)
        assert output is fallback_format


class TestSetup:
    def test_default_base(_, base_logger):
        logger = base_logger("test.logset.core.console.setup.default-base")
        output = console.setup(logging.INFO, logger, None, "%(message)s", True, False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_default_preexisting_handlers(_, logger, prex):
        logger = logger("test.logset.core.console.setup.default-prex")
        output = console.setup(logging.INFO, logger, None, "%(message)s", True, False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_higher_level(_, base_logger):
        logger = base_logger("test.logset.core.console.setup.higher-level")
        output = console.setup(
            logging.WARNING, logger, None, "%(message)s", True, False
        )

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.WARNING

        assert logger.handlers == [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_lower_level(_, base_logger):
        logger = base_logger("test.logset.core.console.setup.lower-level")
        output = console.setup(logging.DEBUG, logger, None, "%(message)s", True, False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.DEBUG

        assert logger.handlers == [output]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    @raises(TypeError, "`format` must be a string or logging.Formatter object")
    def test_invalid_input(_, base_logger):
        logger = base_logger("test.logset.core.console.setup.invalid")
        console.setup(logging.INFO, logger, 5, "%(message)s", True, False)

    def test_explicit_format(_, logger, prex):
        logger = logger("test.logset.core.console.setup.new-format")
        output = console.setup(
            logging.INFO,
            logger,
            "%(asctime)s - %(message)s",
            "%(message)s",
            True,
            False,
        )

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is not prex[1].formatter
        assert output.formatter._fmt == "%(asctime)s - %(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_inherit_format(_, logger, prex):
        logger = logger("test.logset.core.console.setup.inherit-format")
        output = console.setup(logging.INFO, logger, None, "%(message)s", True, False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_fallback_format(_, base_logger):
        logger = base_logger("test.logset.core.console.setup.no-format")
        output = console.setup(logging.INFO, logger, None, "%(message)s", True, False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_clear_existing(_, logger, prex):
        logger = logger("test.logset.core.console.setup.clear")
        output = console.setup(logging.INFO, logger, None, "%(message)s", True, False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == [prex[0], output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_clear_existing(_, logger, prex):
        logger = logger("test.logset.core.console.setup.no-clear")
        output = console.setup(logging.INFO, logger, None, "%(message)s", False, False)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert output.formatter is prex[1].formatter
        assert output.level == logging.INFO

        assert logger.handlers == prex[:] + [output]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_propagate(_, base_logger):
        logger = base_logger("test.logset.core.console.setup.propagate")
        output = console.setup(logging.INFO, logger, None, "%(message)s", True, True)

        assert isinstance(output, StreamHandler)
        assert output.stream is sys.stderr
        assert isinstance(output.formatter, Formatter)
        assert output.formatter._fmt == "%(message)s"
        assert output.level == logging.INFO

        assert logger.handlers == [output]
        assert logger.level == logging.INFO
        assert logger.propagate is True
