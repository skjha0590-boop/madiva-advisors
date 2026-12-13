-- MADIVA Phase 3e: daily refresh at 06:00 IST = 00:30 UTC.  Requires phase3d first.
-- Impact: creates extension pg_cron (if absent) and ONE cron job; no table data changes.
-- ROLLBACK: select cron.unschedule('madiva_reg_generate_daily');
create extension if not exists pg_cron;
select cron.schedule('madiva_reg_generate_daily', '30 0 * * *', $$select public.reg_generate();$$);
-- EVIDENCE after the first scheduled firing (next 06:00 IST):
--   select * from cron.job_run_details order by start_time desc limit 5;
--   select id, status, started_at, finished_at, detail from public.reg_job_log order by id desc limit 5;
