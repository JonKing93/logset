import logging
import sys
from logging import Formatter, StreamHandler

import pytest

from logset._core import _finalize


@pytest.fixture
def stream():
    return StreamHandler(sys.stderr)


class TestLogger:
    def test_base(_, base_logger, stream):
        logger = base_logger("test.logset.core.finalize.logger.base")
        _finalize.logger(logger, logging.INFO, stream, None, False)
        assert stream.level == logging.INFO
        assert stream.formatter is None
        assert logger.handlers == [stream]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_higher_level(_, base_logger, stream):
        logger = base_logger("test.logset.core.finalize.logger.high-level")
        _finalize.logger(logger, logging.WARNING, stream, None, False)
        assert stream.level == logging.WARNING
        assert stream.formatter is None
        assert logger.handlers == [stream]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_lower_level(_, base_logger, stream):
        logger = base_logger("test.logset.core.finalize.logger.low-level")
        _finalize.logger(logger, logging.DEBUG, stream, None, False)
        assert stream.level == logging.DEBUG
        assert stream.formatter is None
        assert logger.handlers == [stream]
        assert logger.level == logging.DEBUG
        assert logger.propagate is False

    def test_formatted(_, base_logger, stream):
        logger = base_logger("test.logset.core.finalize.logger.format")
        format = Formatter("%(message)s")
        _finalize.logger(logger, logging.INFO, stream, format, False)
        assert stream.level == logging.INFO
        assert stream.formatter is format
        assert logger.handlers == [stream]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_no_format(_, base_logger, stream):
        logger = base_logger("test.logset.core.finalize.logger.no-format")
        _finalize.logger(logger, logging.INFO, stream, None, False)
        assert stream.level == logging.INFO
        assert stream.formatter is None
        assert logger.handlers == [stream]
        assert logger.level == logging.INFO
        assert logger.propagate is False

    def test_propagate(_, base_logger, stream):
        logger = base_logger("test.logset.core.finalize.logger.propagate")
        _finalize.logger(logger, logging.INFO, stream, None, True)
        assert stream.level == logging.INFO
        assert stream.formatter is None
        assert logger.handlers == [stream]
        assert logger.level == logging.INFO
        assert logger.propagate is True

    def test_no_propagate(_, base_logger, stream):
        logger = base_logger("test.logset.core.finalize.logger.no-propagate")
        _finalize.logger(logger, logging.INFO, stream, None, False)
        assert stream.level == logging.INFO
        assert stream.formatter is None
        assert logger.handlers == [stream]
        assert logger.level == logging.INFO
        assert logger.propagate is False
