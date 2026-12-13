-- MADIVA Phase 3f: audit_log hardening (finding from Phase 2).  Removes privileges only; deletes no rows.
-- Impact: anon and authenticated lose TRUNCATE, DELETE, UPDATE on public.audit_log (INSERT and SELECT unchanged).
-- Rows affected: 0 (audit_log has 0 rows today).  RLS is not touched.
-- ROLLBACK: grant truncate, delete, update on public.audit_log to anon, authenticated;
revoke truncate, delete, update on public.audit_log from anon, authenticated;
