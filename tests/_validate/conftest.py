import pytest


class _FailsBoolean:
    def __bool__(_):
        raise RuntimeError("Can't convert to boolean")


@pytest.fixture
def fails_bool():
    return _FailsBoolean()
