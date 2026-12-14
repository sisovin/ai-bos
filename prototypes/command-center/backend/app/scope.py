"""Authenticate, resolve membership, and set the transaction-scoped RLS context.

Order (design section 5): session -> principal; membership for (principal, business)
inside the snapshot transaction; require dashboard.view; SET LOCAL context; assert it.
"""
import hashlib
import uuid
from dataclasses import dataclass

import psycopg

from . import errors


@dataclass(frozen=True)
class Scope:
    principal_id: uuid.UUID
    tenant_id: uuid.UUID
    business_id: uuid.UUID
    role: str
    permissions: frozenset[str]


def principal_from_token(cur: psycopg.Cursor, authorization: str | None) -> uuid.UUID:
    """PROTOTYPE fake session: 'Bearer <token>' looked up by SHA-256. Real session design pending."""
    if not authorization or not authorization.startswith("Bearer "):
        errors.raise_(errors.AUTH_REQUIRED)
    token = authorization.removeprefix("Bearer ").strip()
    if not token or len(token) > 256:
        errors.raise_(errors.AUTH_REQUIRED)
    cur.execute(
        "SELECT principal_id FROM proto_session WHERE token_sha256 = %s AND expires_at > now()",
        (hashlib.sha256(token.encode()).hexdigest(),),
    )
    row = cur.fetchone()
    if row is None:
        errors.raise_(errors.AUTH_REQUIRED)
    return row[0]


def resolve(cur: psycopg.Cursor, principal_id: uuid.UUID, business_id: uuid.UUID) -> Scope:
    # membership RLS only exposes the principal's own rows.
    cur.execute("SELECT set_config('app.principal_id', %s, true)", (str(principal_id),))
    cur.execute(
        """SELECT m.tenant_id, m.role,
                  coalesce(array_agg(rp.permission) FILTER (WHERE rp.permission IS NOT NULL), '{}')
             FROM membership m
             LEFT JOIN role_permission rp ON rp.role = m.role
            WHERE m.business_id = %s AND m.principal_id = %s
            GROUP BY m.tenant_id, m.role""",
        (business_id, principal_id),
    )
    row = cur.fetchone()
    if row is None:
        # Same answer for "does not exist" and "not a member": no existence leak.
        errors.raise_(errors.BUSINESS_NOT_FOUND)
    tenant_id, role, perms = row
    scope = Scope(principal_id, tenant_id, business_id, role, frozenset(perms))
    if "dashboard.view" not in scope.permissions:
        errors.raise_(errors.PERMISSION_DENIED)
    cur.execute("SELECT set_config('app.tenant_id', %s, true)", (str(tenant_id),))
    cur.execute("SELECT set_config('app.business_id', %s, true)", (str(business_id),))
    assert_context(cur, scope)
    return scope


def assert_context(cur: psycopg.Cursor, scope: Scope) -> None:
    """Never let an RLS-empty result render as zeros (design failure table)."""
    cur.execute("SELECT app_tenant(), app_business(), app_principal()")
    if cur.fetchone() != (scope.tenant_id, scope.business_id, scope.principal_id):
        raise RuntimeError("RLS context mismatch")
