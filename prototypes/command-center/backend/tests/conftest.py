"""Test harness: fresh disposable database, schema, synthetic seed; app connects as aibos_app.

Env: TEST_PG_SUPER (superuser DSN to the maintenance db), default postgresql://postgres@127.0.0.1:5433/postgres
"""
import os
import subprocess
import sys
import uuid
from pathlib import Path

import psycopg
import pytest
from fastapi.testclient import TestClient
from psycopg_pool import ConnectionPool

from app.config import Settings
from app.main import create_app

ROOT = Path(__file__).resolve().parents[1]
SUPER = os.environ.get("TEST_PG_SUPER", "postgresql://postgres@127.0.0.1:5433/postgres")
DB = "cc_test"
NS = uuid.UUID("6f1c2b0e-0000-4000-8000-00000000c0de")


def uid(name: str) -> str:
    return str(uuid.uuid5(NS, name))


def _url(user: str, pw: str, db: str) -> str:
    p = psycopg.conninfo.conninfo_to_dict(SUPER)
    return f"postgresql://{user}:{pw}@{p.get('host', '127.0.0.1')}:{p.get('port', 5432)}/{db}"


@pytest.fixture(scope="session")
def db_urls():
    with psycopg.connect(SUPER, autocommit=True) as c:
        c.execute(f"DROP DATABASE IF EXISTS {DB}")
        for r in ("aibos_app", "aibos_owner"):
            c.execute(f"DROP ROLE IF EXISTS {r}")
        c.execute(f"CREATE DATABASE {DB}")
    p = psycopg.conninfo.conninfo_to_dict(SUPER)
    env = dict(os.environ, PGSUPER_URL=f"postgresql://{p.get('user','postgres')}@{p.get('host')}:{p.get('port')}/{DB}",
               AIBOS_OWNER_PASSWORD="test-owner-pw", AIBOS_APP_PASSWORD="test-app-pw", PYTHON=sys.executable)
    subprocess.run(["bash", str(ROOT / "scripts/init_db.sh")], check=True, env=env, capture_output=True)
    return {"app": _url("aibos_app", "test-app-pw", DB), "owner": _url("aibos_owner", "test-owner-pw", DB),
            "super": env["PGSUPER_URL"]}


@pytest.fixture(scope="session")
def pool(db_urls):
    p = ConnectionPool(db_urls["app"], min_size=1, max_size=4, kwargs={"autocommit": True}, open=True)
    yield p
    p.close()


@pytest.fixture()
def settings(db_urls):
    return Settings(database_url=db_urls["app"])


@pytest.fixture()
def client(settings, pool):
    return TestClient(create_app(settings, pool), raise_server_exceptions=False)


def auth(principal: str) -> dict:
    return {"Authorization": f"Bearer dev-{principal}"}


def cc(client, biz: str, principal: str | None, **params):
    headers = auth(principal) if principal else {}
    return client.get(f"/v1/businesses/{uid(biz)}/command-center", headers=headers, params=params)
