"""Unit tests for database connection helpers."""

from unittest.mock import AsyncMock

import pytest
from pybmpmon.database.connection import (
    _decode_macaddr,
    _encode_macaddr,
    init_connection,
)


class TestMacaddrCodec:
    """Test MACADDR binary codec used for legacy MACADDR columns."""

    def test_encode_colon_separated(self) -> None:
        assert _encode_macaddr("aa:bb:cc:dd:ee:ff") == b"\xaa\xbb\xcc\xdd\xee\xff"

    def test_encode_dash_separated(self) -> None:
        assert _encode_macaddr("08-00-2b-01-02-03") == b"\x08\x00\x2b\x01\x02\x03"

    def test_encode_bytes_passthrough(self) -> None:
        assert (
            _encode_macaddr(b"\x00\x11\x22\x33\x44\x55") == b"\x00\x11\x22\x33\x44\x55"
        )

    def test_encode_none(self) -> None:
        assert _encode_macaddr(None) is None

    def test_decode(self) -> None:
        assert _decode_macaddr(b"\xaa\xbb\xcc\xdd\xee\xff") == "aa:bb:cc:dd:ee:ff"

    def test_decode_none(self) -> None:
        assert _decode_macaddr(None) is None

    @pytest.mark.asyncio
    async def test_init_connection_registers_binary_macaddr_codec(self) -> None:
        conn = AsyncMock()

        await init_connection(conn)

        conn.set_type_codec.assert_awaited_once_with(
            "macaddr",
            encoder=_encode_macaddr,
            decoder=_decode_macaddr,
            schema="pg_catalog",
            format="binary",
        )
