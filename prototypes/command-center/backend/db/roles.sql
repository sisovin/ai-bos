-- PROTOTYPE ONLY. Run as a superuser on a local, disposable database.
-- Passwords come from psql variables (see scripts/init_db.sh); never commit real ones.
CREATE ROLE aibos_owner LOGIN PASSWORD :'owner_pw';
CREATE ROLE aibos_app LOGIN NOBYPASSRLS PASSWORD :'app_pw';
