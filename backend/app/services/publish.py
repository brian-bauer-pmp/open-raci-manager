"""Atomic publish service (D1).

Single transaction: lock matrix -> verify expected_version ->
validate exactly one 'A' per live row -> write immutable
raci_versions + raci_version_rows + raci_version_assignments ->
supersede prior published version -> bump lock_version -> audit.
Any failure rolls back everything.
"""
import hashlib
import json
import uuid

from sqlalchemy import func, select, text, update
from sqlalchemy.orm import Session

from app.models.tables import (
    Assignment, AuditEvent, RaciMatrix, RaciRow, RaciVersion,
    RaciVersionAssignment, RaciVersionRow,
)


class PublishError(Exception):
    def __init__(self, status_code: int, detail: str):
        super().__init__(detail)
        self.status_code = status_code
        self.detail = detail


def publish_matrix(db: Session, matrix_id: uuid.UUID,
                   expected_version: int, actor_id: uuid.UUID
                   ) -> RaciVersion:
    # Lock the matrix row for the duration of the transaction.
    matrix = db.scalar(
        select(RaciMatrix)
        .where(RaciMatrix.id == matrix_id)
        .with_for_update())
    if matrix is None:
        raise PublishError(404, "Matrix not found")
    if matrix.status == "locked":
        raise PublishError(409, "Matrix is locked")
    if matrix.lock_version != expected_version:
        raise PublishError(
            409, f"Stale expected_version: have {matrix.lock_version}")

    rows = db.scalars(
        select(RaciRow).where(RaciRow.matrix_id == matrix_id)
        .order_by(RaciRow.seq)).all()
    if not rows:
        raise PublishError(422, "Cannot publish an empty matrix")

    assignments = db.scalars(
        select(Assignment).where(
            Assignment.row_id.in_([r.id for r in rows]))).all()
    by_row: dict[uuid.UUID, list[Assignment]] = {}
    for a in assignments:
        by_row.setdefault(a.row_id, []).append(a)

    # D1 draft-layer validation: exactly one 'A' per row.
    for row in rows:
        acct = [a for a in by_row.get(row.id, []) if a.raci_value == "A"]
        if len(acct) != 1:
            raise PublishError(
                422, f"Row {row.seq} must have exactly one Accountable "
                     f"(found {len(acct)})")

    # Next version number.
    next_no = (db.scalar(
        select(func.max(RaciVersion.version_no)).where(
            RaciVersion.matrix_id == matrix_id)) or 0) + 1

    snapshot = {
        "matrix_id": str(matrix.id),
        "version_no": next_no,
        "rows": [
            {"seq": r.seq, "name": r.name, "description": r.description,
             "assignments": [
                 {"person_id": str(a.person_id),
                  "raci_value": a.raci_value}
                 for a in by_row.get(r.id, [])]}
            for r in rows],
    }
    snapshot_hash = hashlib.sha256(
        json.dumps(snapshot, sort_keys=True).encode()).digest()

    # Supersede prior published versions BEFORE inserting the new
    # one (which is itself 'published').
    db.execute(
        update(RaciVersion)
        .where(RaciVersion.matrix_id == matrix_id,
               RaciVersion.status == "published")
        .values(status="superseded"))

    version = RaciVersion(
        matrix_id=matrix.id, version_no=next_no, status="published",
        snapshot=snapshot, snapshot_hash=snapshot_hash,
        published_by=actor_id, published_at=func.now())
    db.add(version)
    db.flush()  # need version.id for children

    # Normalized version-scoped copies (D1 integrity boundary).
    vrow_ids: dict[uuid.UUID, uuid.UUID] = {}
    for r in rows:
        vr = RaciVersionRow(version_id=version.id, seq=r.seq,
                            name=r.name)
        db.add(vr)
        db.flush()
        vrow_ids[r.id] = vr.id
        for a in by_row.get(r.id, []):
            db.add(RaciVersionAssignment(
                version_row_id=vr.id, person_id=a.person_id,
                raci_value=a.raci_value))

    matrix.lock_version += 1
    matrix.updated_at = func.now()

    db.add(AuditEvent(
        actor_user_id=actor_id, actor_role="U01",
        action="raci.publish", entity_type="raci_version",
        entity_id=version.id,
        after_ref={"version_no": next_no}))
    db.flush()
    return version
