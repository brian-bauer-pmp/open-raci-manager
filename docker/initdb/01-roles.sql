-- Least-privilege roles for local development.
-- raci_owner: owns schema, runs migrations (never used by app).
-- raci_app:   runtime role — DML on domain tables; immutable-table
--             write revocations are applied by migration 0001 once
--             the tables exist.

CREATE ROLE raci_app LOGIN PASSWORD 'dev-only-not-a-secret';
GRANT CONNECT ON DATABASE raci_dev TO raci_app;
GRANT USAGE ON SCHEMA public TO raci_app;

-- Future tables created by raci_owner get app-role DML by default;
-- migration 0001 then revokes writes on immutable tables.
ALTER DEFAULT PRIVILEGES FOR ROLE raci_owner IN SCHEMA public
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO raci_app;
ALTER DEFAULT PRIVILEGES FOR ROLE raci_owner IN SCHEMA public
  GRANT USAGE, SELECT ON SEQUENCES TO raci_app;
