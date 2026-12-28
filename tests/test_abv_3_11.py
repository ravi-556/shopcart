# added to the standard library in Python 3.11; doesn't exist in 3.10

import sys

import pytest

pytestmark = pytest.mark.skipif(sys.version_info < (3, 11), reason="tomllib needs Python 3.11+")


def test_parse_toml():
    import tomllib

    data = tomllib.loads('name = "shopcart"')
    assert data["name"] == "shopcart"
