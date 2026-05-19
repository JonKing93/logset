import sys
from logging import INFO, FileHandler, Formatter, StreamHandler, getLogger
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler

import pytest


@pytest.fixture
def base_logger():
    def logger(name):
        logger = getLogger(name)
        logger.setLevel(INFO)
        logger.propagate = True
        return logger

    return logger


@pytest.fixture
def log_path(tmp_path):
    return tmp_path / "test.log"


@pytest.fixture
def nested_log_path(tmp_path):
    return tmp_path / "test" / "missing" / "parent" / "test.log"


@pytest.fixture
def other_log(tmp_path):
    return tmp_path / "other-file.log"


#####
# Handler factories
#####


def _formatted(handler, format):
    formatter = Formatter(format)
    handler.setFormatter(formatter)
    return handler


def _stream(format):
    handler = StreamHandler(sys.stderr)
    return _formatted(handler, format)


def _file(path, format):
    handler = FileHandler(path)
    return _formatted(handler, format)


def _rotating(path, format):
    handler = RotatingFileHandler(path, maxBytes=50000, backupCount=1)
    return _formatted(handler, format)


def _timed(path, format):
    handler = TimedRotatingFileHandler(path, when="D", interval=1, backupCount=1)
    return _formatted(handler, format)


#####
# Pre-existing handlers
#####


@pytest.fixture
def existing_console_handlers(log_path):
    return [
        _file(log_path, "%(asctime)s - %(message)s"),
        _stream("%(message)s"),
        _stream("%(asctime)s - %(message)s"),
    ]


@pytest.fixture
def existing_file_handlers(log_path, other_log):
    return [
        _stream("%(message)s"),
        _file(log_path, "%(asctime)s - %(message)s"),
        _rotating(log_path, "%(message)s"),
        _timed(log_path, "%(message)s"),
        _file(other_log, "Other - %(asctime)s - %(message)s"),
    ]
