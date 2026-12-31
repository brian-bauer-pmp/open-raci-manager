"""Reader adapter contract (M03_ARCHITECTURE §1).

An adapter turns raw file bytes into ParsedSheet objects.
Adapters MUST NOT persist anything, MUST NOT execute formulas,
and MUST raise SpreadsheetFormatError on unsafe/unsupported
input. Security limits are enforced by the pipeline before and
during parsing.
"""
from __future__ import annotations

from typing import Protocol

from ..canonical import ParsedSheet


class SpreadsheetFormatError(Exception):
    """Fatal format/security rejection. `code` is an IMP-* code."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


class SpreadsheetReader(Protocol):
    extensions: tuple[str, ...]

    def parse(self, data: bytes) -> list[ParsedSheet]:
        """Return parsed sheets or raise SpreadsheetFormatError."""
        ...
