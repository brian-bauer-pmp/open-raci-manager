"""Ephemeral in-memory staging (REQ-08/09/26 partial, B-03/B-05).

NO durable persistence: parsed rows live only in memory inside an
ImportSession; cleanup() drops all references deterministically.
No temp files are created, so there is nothing to leak on crash —
the OS reclaims memory. Production file retention is prohibited
until #51 resolves (fail-closed).
"""
from __future__ import annotations

import uuid
from dataclasses import dataclass, field

from .canonical import CanonicalRow
from .errors import ImportIssue


@dataclass
class ImportSession:
    """One staging session = one in-memory import attempt."""
    session_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    state: str = "UPLOADED"   # UPLOADED -> VALIDATED -> STAGED | FAILED
    issues: list[ImportIssue] = field(default_factory=list)
    staged_rows: list[CanonicalRow] = field(default_factory=list)
    _cleaned: bool = False

    def transition(self, new_state: str) -> None:
        allowed = {
            "UPLOADED": {"VALIDATING", "FAILED", "CANCELLED"},
            "VALIDATING": {"REVIEW", "FAILED", "CANCELLED"},
            "REVIEW": {"IMPORTED", "FAILED", "CANCELLED"},
            "IMPORTED": set(), "FAILED": set(), "CANCELLED": set(),
        }
        if new_state not in allowed.get(self.state, set()):
            raise ValueError(
                f"illegal import state transition "
                f"{self.state} -> {new_state}")
        self.state = new_state

    def cleanup(self) -> None:
        """Deterministic cleanup: drop all retained data."""
        self.staged_rows.clear()
        self.issues.clear()
        self._cleaned = True

    @property
    def cleaned(self) -> bool:
        return self._cleaned

    def __enter__(self) -> "ImportSession":
        return self

    def __exit__(self, *exc) -> None:
        self.cleanup()
