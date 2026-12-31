"""Minimal M02 foundation endpoints — only what Cycle 1 needs to
verify the data model. No ownership transfers, uploads, matching,
reporting, or UI (later cycles)."""
import uuid

from fastapi import APIRouter, Depends, Query, Request
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_principal
from app.auth.permissions import require_any_role, require_role
from app.auth.principal import Principal, scope_allows
from app.models.tables import (
    Assignment, AuditEvent, Person, Project, RaciMatrix, RaciRow,
    RaciVersion, RaciVersionAssignment, RaciVersionRow,
)
from app.services.publish import PublishError, publish_matrix

router = APIRouter(prefix="/api/v1", tags=["raci"])


class MatrixCreate(BaseModel):
    project_id: uuid.UUID
    name: str = Field(min_length=1, max_length=200)


class RowCreate(BaseModel):
    seq: int = Field(ge=1)
    name: str = Field(min_length=1, max_length=300)
    description: str | None = None


class AssignmentPut(BaseModel):
    person_id: uuid.UUID
    raci_value: str = Field(pattern="^[RACIN]$")


class PublishRequest(BaseModel):
    expected_version: int


def _matrix_out(m: RaciMatrix) -> dict:
    return {"id": str(m.id), "project_id": str(m.project_id),
            "name": m.name, "status": m.status,
            "lock_version": m.lock_version}


@router.post("/matrices", status_code=201)
def create_matrix(body: MatrixCreate,
                  principal: Principal = Depends(get_principal),
                  db: Session = Depends(get_db)) -> dict:
    """U01 (global) or U04 with a grant covering the project —
    U04 creates drafts only (PERMISSIONS: drafts only)."""
    project = db.get(Project, body.project_id)
    if project is None:
        raise PublishError(404, "Project not found")
    if not (_is_global_u01(principal)
            or _u04_covers(principal, "project", project.id,
                           {("org", project.org_id)})):
        from app.auth.permissions import Forbidden
        raise Forbidden("Matrix creation requires U01 or "
                        "project-scoped U04")
    m = RaciMatrix(project_id=project.id, name=body.name,
                   created_by=principal.user_id)
    db.add(m)
    db.commit()
    db.refresh(m)
    return _matrix_out(m)


def _matrix_ancestors(db: Session, m: RaciMatrix
                      ) -> set[tuple[str, uuid.UUID]]:
    project = db.get(Project, m.project_id)
    ancestors: set[tuple[str, uuid.UUID]] = set()
    if project is not None:
        ancestors.add(("project", project.id))
        ancestors.add(("org", project.org_id))
    return ancestors


def _is_global_u01(principal: Principal) -> bool:
    return any(r.code == "U01" and r.scope_type is None
               for r in principal.roles)


def _u04_covers(principal: Principal, scope_type: str,
                scope_id: uuid.UUID,
                ancestors: set[tuple[str, uuid.UUID]]) -> bool:
    """U04 draft-authority check: a U04 grant covering the target
    scope (ancestor-inclusive, same rule as visibility)."""
    return any(r.code == "U04"
               and scope_allows(r, scope_type, scope_id, ancestors)
               for r in principal.roles)


def _require_draft_editor(principal: Principal, db: Session,
                          m: RaciMatrix) -> None:
    """Draft-edit authorization (PERMISSIONS/AUTHZ_MODEL): global
    U01, or U04 holding a scope grant covering the matrix who
    created it — and only while status='draft'. Publish remains
    U01-only (NA-02)."""
    if _is_global_u01(principal):
        return
    if (m.status == "draft"
            and m.created_by == principal.user_id
            and _u04_covers(principal, "matrix", m.id,
                            _matrix_ancestors(db, m))):
        return
    from app.auth.permissions import Forbidden
    raise Forbidden("Draft editing requires U01 or own-draft U04 "
                    "scope grant")


def _load_editable_matrix(matrix_id: uuid.UUID,
                          principal: Principal,
                          db: Session) -> RaciMatrix:
    m = db.get(RaciMatrix, matrix_id)
    # 404 (not 403) on invisible matrices — no cross-tenant leak.
    if m is None or not _can_view(principal, db, m):
        raise PublishError(404, "Matrix not found")
    _require_draft_editor(principal, db, m)
    return m


def _can_view(principal: Principal, db: Session, m: RaciMatrix
              ) -> bool:
    """Q2 scope model: any role grant covering the matrix's
    project/org ancestors grants read visibility. No grant -> deny
    (cross-tenant isolation)."""
    ancestors = _matrix_ancestors(db, m)
    return any(scope_allows(r, "matrix", m.id, ancestors)
               for r in principal.roles)


@router.get("/matrices")
def list_matrices(principal: Principal = Depends(get_principal),
                  db: Session = Depends(get_db),
                  limit: int = Query(50, ge=1, le=200),
                  offset: int = Query(0, ge=0)) -> dict:
    visible = [m for m in db.scalars(select(RaciMatrix)).all()
               if _can_view(principal, db, m)]
    return {"items": [_matrix_out(m)
                      for m in visible[offset:offset + limit]],
            "total": len(visible), "limit": limit,
            "offset": offset}


@router.get("/matrices/{matrix_id}")
def get_matrix(matrix_id: uuid.UUID,
               principal: Principal = Depends(get_principal),
               db: Session = Depends(get_db)) -> dict:
    m = db.get(RaciMatrix, matrix_id)
    if m is None or not _can_view(principal, db, m):
        # 404 (not 403) avoids leaking cross-tenant existence.
        raise PublishError(404, "Matrix not found")
    rows = db.scalars(
        select(RaciRow).where(RaciRow.matrix_id == m.id)
        .order_by(RaciRow.seq)).all()
    return {**_matrix_out(m),
            "rows": [{"id": str(r.id), "seq": r.seq, "name": r.name}
                     for r in rows]}


class MatrixPatch(BaseModel):
    name: str | None = Field(default=None, min_length=1,
                             max_length=200)


@router.patch("/matrices/{matrix_id}")
def patch_matrix(matrix_id: uuid.UUID, body: MatrixPatch,
                 principal: Principal = Depends(get_principal),
                 db: Session = Depends(get_db)) -> dict:
    """Draft-only metadata edit (contract PATCH /matrices/{id})."""
    m = _load_editable_matrix(matrix_id, principal, db)
    if m.status != "draft":
        from app.auth.permissions import Forbidden
        raise Forbidden("Only draft matrices can be edited")
    if body.name is not None:
        m.name = body.name.strip()
        db.commit()
        db.refresh(m)
    return _matrix_out(m)


@router.post("/matrices/{matrix_id}/rows", status_code=201)
def add_row(matrix_id: uuid.UUID, body: RowCreate,
            principal: Principal = Depends(get_principal),
            db: Session = Depends(get_db)) -> dict:
    m = _load_editable_matrix(matrix_id, principal, db)
    row = RaciRow(matrix_id=m.id, seq=body.seq, name=body.name,
                  description=body.description)
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise PublishError(409, "Duplicate row seq for matrix")
    return {"id": str(row.id), "seq": row.seq, "name": row.name}


@router.put("/rows/{row_id}/assignments")
def put_assignment(row_id: uuid.UUID, body: AssignmentPut,
                   principal: Principal = Depends(get_principal),
                   db: Session = Depends(get_db)) -> dict:
    """Upsert (row, person) assignment. The one-Accountable partial
    unique index rejects a second 'A' atomically -> 409."""
    row = db.get(RaciRow, row_id)
    m = db.get(RaciMatrix, row.matrix_id) if row else None
    # uniform 404 — no existence leak for rows in invisible matrices
    if m is None or not _can_view(principal, db, m):
        raise PublishError(404, "Row not found")
    _require_draft_editor(principal, db, m)
    if db.get(Person, body.person_id) is None:
        raise PublishError(404, "Person not found")
    existing = db.scalar(
        select(Assignment).where(
            Assignment.row_id == row_id,
            Assignment.person_id == body.person_id))
    if existing is not None:
        existing.raci_value = body.raci_value
    else:
        db.add(Assignment(row_id=row_id, person_id=body.person_id,
                          raci_value=body.raci_value))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise PublishError(
            409, "Assignment violates constraint (e.g. second "
                 "Accountable on row)")
    return {"row_id": str(row_id), "person_id": str(body.person_id),
            "raci_value": body.raci_value}


@router.post("/matrices/{matrix_id}/publish", status_code=201)
def publish(matrix_id: uuid.UUID, body: PublishRequest,
            request: Request,
            principal: Principal = Depends(get_principal),
            db: Session = Depends(get_db)) -> dict:
    require_role(principal, "U01")
    try:
        version = publish_matrix(db, matrix_id,
                                 body.expected_version,
                                 principal.user_id)
        db.commit()
    except PublishError as e:
        db.rollback()
        raise
    return {"id": str(version.id), "version_no": version.version_no,
            "status": version.status,
            "snapshot_hash": version.snapshot_hash.hex()}


@router.get("/matrices/{matrix_id}/versions")
def list_versions(matrix_id: uuid.UUID,
                  principal: Principal = Depends(get_principal),
                  db: Session = Depends(get_db),
                  limit: int = Query(50, ge=1, le=200),
                  offset: int = Query(0, ge=0)) -> dict:
    m = db.get(RaciMatrix, matrix_id)
    if m is None or not _can_view(principal, db, m):
        raise PublishError(404, "Matrix not found")
    versions = db.scalars(
        select(RaciVersion).where(RaciVersion.matrix_id == matrix_id)
        .order_by(RaciVersion.version_no)).all()
    return {"items": [{"id": str(v.id), "version_no": v.version_no,
                       "status": v.status}
                      for v in versions[offset:offset + limit]],
            "total": len(versions), "limit": limit,
            "offset": offset}


@router.get("/versions/{version_id}")
def get_version(version_id: uuid.UUID,
                principal: Principal = Depends(get_principal),
                db: Session = Depends(get_db)) -> dict:
    v = db.get(RaciVersion, version_id)
    if v is None:
        raise PublishError(404, "Version not found")
    m = db.get(RaciMatrix, v.matrix_id)
    if m is None or not _can_view(principal, db, m):
        raise PublishError(404, "Version not found")
    rows = db.scalars(
        select(RaciVersionRow).where(RaciVersionRow.version_id == v.id)
        .order_by(RaciVersionRow.seq)).all()
    assigns = db.scalars(
        select(RaciVersionAssignment).where(
            RaciVersionAssignment.version_row_id.in_(
                [r.id for r in rows]))).all() if rows else []
    by_vrow = {}
    for a in assigns:
        by_vrow.setdefault(a.version_row_id, []).append(
            {"person_id": str(a.person_id),
             "raci_value": a.raci_value})
    return {"id": str(v.id), "matrix_id": str(v.matrix_id),
            "version_no": v.version_no, "status": v.status,
            "snapshot_hash": v.snapshot_hash.hex(),
            "rows": [{"seq": r.seq, "name": r.name,
                      "assignments": by_vrow.get(r.id, [])}
                     for r in rows]}


@router.get("/audit/events")
def audit_events(entity_type: str | None = None,
                 entity_id: uuid.UUID | None = None,
                 principal: Principal = Depends(get_principal),
                 db: Session = Depends(get_db),
                 limit: int = Query(100, ge=1, le=500),
                 offset: int = Query(0, ge=0)) -> dict:
    """U01: full audit view. U02: summary view (no actor identity)
    per API_CONTRACTS."""
    require_any_role(principal, "U01", "U02")
    is_admin = any(r.code == "U01" and r.scope_type is None
                   for r in principal.roles)
    q = select(AuditEvent).order_by(AuditEvent.created_at)
    if entity_type:
        q = q.where(AuditEvent.entity_type == entity_type)
    if entity_id:
        q = q.where(AuditEvent.entity_id == entity_id)
    events = db.scalars(q.offset(offset).limit(limit)).all()
    items = []
    for e in events:
        item = {"id": str(e.id), "action": e.action,
                "entity_type": e.entity_type,
                "entity_id": str(e.entity_id),
                "created_at": e.created_at.isoformat()}
        if is_admin:
            item["actor_user_id"] = (str(e.actor_user_id)
                                     if e.actor_user_id else None)
        items.append(item)
    return {"items": items, "limit": limit, "offset": offset}
