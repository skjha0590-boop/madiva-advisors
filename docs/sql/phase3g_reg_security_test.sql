-- MADIVA Phase 3g: security test of reg_* tables.  Runs inside a transaction that is ROLLED BACK.
-- Expected: anon and authenticated: select = ok on all 9 tables; insert, update, delete, truncate = DENIED; reg_emit execute = DENIED.
-- It contains a TRUNCATE attempt (inside a blocked role), which is why Supabase asks for confirmation.
begin;
create temp table res(role_name text, tbl text, op text, outcome text) on commit drop;
grant all on res to anon, authenticated;
do $$
declare r text; t text; n int;
begin
 foreach r in array array['anon','authenticated'] loop
  execute format('set local role %I', r);
  foreach t in array array['reg_rule','reg_occurrence','reg_category','reg_taxpayer','reg_notice','reg_meta','reg_job_log','reg_source','reg_source_run'] loop
   begin execute format('select count(*) from public.%I',t) into n; insert into res values (r,t,'select','ok rows='||n); exception when others then insert into res values (r,t,'select','DENIED'); end;
   begin execute format('insert into public.%I select * from public.%I limit 0',t,t); insert into res values (r,t,'insert','NO-ERROR(0 rows)'); exception when others then insert into res values (r,t,'insert','DENIED'); end;
   begin execute format('update public.%I set ctid=ctid where false',t); insert into res values (r,t,'update','NO-ERROR'); exception when others then insert into res values (r,t,'update','DENIED'); end;
   begin execute format('delete from public.%I where false',t); insert into res values (r,t,'delete','NO-ERROR'); exception when others then insert into res values (r,t,'delete','DENIED'); end;
   begin execute format('truncate public.%I',t); insert into res values (r,t,'truncate','ALLOWED-BAD'); exception when others then insert into res values (r,t,'truncate','DENIED'); end;
  end loop;
  reset role;
 end loop;
end $$;
select op, outcome, count(*) from res group by 1,2 order by 1,2;
rollback;
