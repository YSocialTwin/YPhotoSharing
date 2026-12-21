"""The human gateway never listens outside loopback (same rule as YForum and YDating)."""

import pytest

from YPhotoSharing.YGateway.http import is_loopback, serve


@pytest.mark.parametrize("host", ["0.0.0.0", "::", "192.0.2.10", "example.org"])
def test_gateway_refuses_non_loopback_hosts(host):
    with pytest.raises(ValueError):
        serve(None, "t" * 32, host, 0)


def test_loopback_hosts():
    assert is_loopback("127.0.0.1") and is_loopback("::1") and is_loopback("localhost")
