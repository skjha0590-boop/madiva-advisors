-- Phase 4C: make audit history and change history append-only.
-- IMPACT: no rows changed. Blocks later edits/removals of audit_log, master_change and reg_due_revision.
-- ROLLBACK: drop the three triggers below and drop function mdm_block_remove(); grants can be re-issued if needed.
revoke update, delete, truncate on public.audit_log from public, anon, authenticated;
revoke delete, truncate on public.master_change, public.reg_due_revision from public, anon, authenticated;
drop trigger if exists audit_log_immutable_t on public.audit_log;
create trigger audit_log_immutable_t before update or delete on public.audit_log for each row execute function public.mdm_block_remove();
drop trigger if exists mc_nodelete on public.master_change;
create trigger mc_nodelete before delete on public.master_change for each row execute function public.mdm_block_remove();
drop trigger if exists rdr_nodelete on public.reg_due_revision;
create trigger rdr_nodelete before delete on public.reg_due_revision for each row execute function public.mdm_block_remove();
