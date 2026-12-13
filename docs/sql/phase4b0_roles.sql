-- Phase 4B-0: add two roles to the existing app_role enum (additive; no policy or data changes).
-- ROLLBACK: enum values cannot be dropped in Postgres; unused values are harmless.
alter type public.app_role add value if not exists 'manager';
alter type public.app_role add value if not exists 'auditor';
