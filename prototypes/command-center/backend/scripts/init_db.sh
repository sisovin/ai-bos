#!/usr/bin/env bash
# PROTOTYPE: create roles, schema and synthetic seed on a LOCAL disposable database.
# Required env: PGSUPER_URL (superuser DSN to a fresh database), AIBOS_OWNER_PASSWORD, AIBOS_APP_PASSWORD
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
: "${PGSUPER_URL:?}" "${AIBOS_OWNER_PASSWORD:?}" "${AIBOS_APP_PASSWORD:?}"
psql "$PGSUPER_URL" -v ON_ERROR_STOP=1 -v owner_pw="$AIBOS_OWNER_PASSWORD" -v app_pw="$AIBOS_APP_PASSWORD" -f "$here/db/roles.sql"
db="$(psql "$PGSUPER_URL" -Atc 'select current_database()')"
psql "$PGSUPER_URL" -v ON_ERROR_STOP=1 -c "ALTER DATABASE \"$db\" OWNER TO aibos_owner" -c "ALTER SCHEMA public OWNER TO aibos_owner"
owner_url="$(python3 -c 'import sys,urllib.parse as u;p=u.urlparse(sys.argv[1]);print(p._replace(netloc=f"aibos_owner:{u.quote(sys.argv[2])}@{p.hostname}:{p.port or 5432}").geturl())' "$PGSUPER_URL" "$AIBOS_OWNER_PASSWORD")"
psql "$owner_url" -v ON_ERROR_STOP=1 -f "$here/db/schema.sql"
"${PYTHON:-python3}" "$here/db/seed.py" "$owner_url" "${SEED_SCALE:-1}"
echo "init_db: done (synthetic data only)"
