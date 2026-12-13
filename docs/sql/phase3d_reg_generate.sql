-- MADIVA Phase 3d: calendar generator.  Safe to re-run (idempotent).
-- IMPACT PREVIEW (measured 13 Dec 2026 against the live database, read-only):
--   reg_occurrence rows now ............ 0
--   rows INSERTED by one run ........... 291  (IT 13, PT 20, EPF 36, GST 166, LLP 3, MCA 9, OTH 1, TDS 43)
--   rows UPDATED by a repeat run ....... up to 291 (same keys, refreshed values)
--   rows DELETED by a run .............. 0 today; later runs delete only rows inside the regenerated
--                                        window (today-90 .. today+430) not rewritten by that run
--   reg_job_log rows INSERTED .......... 1 per run
--   Tables touched: reg_occurrence, reg_job_log only. No client table, no audit_log, no reg_rule change.
--   Equivalence check: md5 of the 291 generated keys equals md5 of the website's static data (3c528bd5a5edaeff248bf590f98fe2c5).
-- ROLLBACK: delete from public.reg_occurrence;  (derived data; rebuilt by the next run)
create or replace function public.reg_generate(p_from date default null, p_to date default null)
returns jsonb
language plpgsql
security invoker
set search_path = public
as $fn$
declare
  v_from date := coalesce(p_from, (now() at time zone 'Asia/Kolkata')::date - 90);
  v_to   date := coalesce(p_to,   (now() at time zone 'Asia/Kolkata')::date + 430);
  v_run bigint;
  r record; it jsonb;
  y int; m int; d int; a int; pm int; py int;
  s jsonb; t text; cnt int; n_rules int := 0;
  monl text[] := array['January','February','March','April','May','June','July','August','September','October','November','December'];
  ql jsonb := '{"1":"Oct-Dec","4":"Jan-Mar","7":"Apr-Jun","10":"Jul-Sep"}'::jsonb;
  y0 int; y1 int;
  mm jsonb; last_d date;
begin
  y0 := extract(year from v_from)::int - 1;
  y1 := extract(year from v_to)::int + 1;
  insert into reg_job_log(job,status,detail) values ('reg_generate','running',jsonb_build_object('from',v_from,'to',v_to)) returning id into v_run;
  begin
    for r in select * from reg_rule where active order by id loop
      s := r.sched; t := s->>'t';
      if t is null or t = 'E' then continue; end if;
      n_rules := n_rules + 1;
      if t = 'M' then
        for y in y0..y1 loop for m in 1..12 loop
          if s ? 'months' and not (s->'months') @> to_jsonb(m) then continue; end if;
          d := coalesce((s->'ex'->>(m::text))::int, (s->>'d')::int);
          pm := case when m=1 then 12 else m-1 end; py := case when m=1 then y-1 else y end;
          perform reg_emit(r.id, reg_mk(y,m,d), monl[pm]||' '||py, null, false, coalesce((s->>'rep')::boolean,false), null, v_run, v_from, v_to);
        end loop; end loop;
      elsif t = 'Q' then
        for y in y0..y1 loop for mm in select * from jsonb_array_elements(s->'months') loop
          m := (mm#>>'{}')::int; py := case when m=1 then y-1 else y end;
          perform reg_emit(r.id, reg_mk(y,m,(s->>'d')::int), (ql->>(m::text))||' '||py, null, false, coalesce((s->>'rep')::boolean,false), null, v_run, v_from, v_to);
        end loop; end loop;
      elsif t = 'Y' then
        for y in y0..y1 loop
          a := case when s->>'lab'='cur' then (case when (s->>'m')::int>=4 then y else y-1 end) else y-1 end;
          perform reg_emit(r.id, reg_mk(y,(s->>'m')::int,(s->>'d')::int), reg_label(r.category,a), null, false, coalesce((s->>'rep')::boolean,false), null, v_run, v_from, v_to);
        end loop;
      elsif t = 'Y2' then
        for y in y0..y1 loop
          perform reg_emit(r.id, reg_mk(y,(s->'a'->>0)::int,(s->'a'->>1)::int), 'Apr-Sep '||y||' ('||reg_fy(y)||')', null, false, coalesce((s->>'rep')::boolean,false), null, v_run, v_from, v_to);
          perform reg_emit(r.id, reg_mk(y,(s->'b'->>0)::int,(s->'b'->>1)::int), 'Oct-Mar ('||reg_fy(y-1)||')', null, false, coalesce((s->>'rep')::boolean,false), null, v_run, v_from, v_to);
        end loop;
      elsif t = 'M30' then
        for y in y0..y1 loop for m in 1..12 loop
          last_d := (make_date(y,m,1) + interval '1 month - 1 day')::date;
          perform reg_emit(r.id, last_d + 30, monl[m]||' '||y, null, false, coalesce((s->>'rep')::boolean,false), null, v_run, v_from, v_to);
        end loop; end loop;
      elsif t = 'X' then
        for it in select * from jsonb_array_elements(s->'items') loop
          perform reg_emit(r.id, (it->>'date')::date, it->>'per', it->>'orig', coalesce((it->>'ext')::boolean,false), coalesce((it->>'rep')::boolean,false) or coalesce((s->>'rep')::boolean,false), it->>'nx', v_run, v_from, v_to);
        end loop;
      end if;
    end loop;
    delete from reg_occurrence where due_date between v_from and v_to and run_id is distinct from v_run;
    select count(*) into cnt from reg_occurrence where run_id = v_run;
    update reg_job_log set status='success', finished_at=now(), detail=detail||jsonb_build_object('occurrences',cnt,'rules_scheduled',n_rules) where id=v_run;
    return jsonb_build_object('run_id',v_run,'status','success','occurrences',cnt,'rules_scheduled',n_rules);
  exception when others then
    update reg_job_log set status='failed', finished_at=now(), detail=detail||jsonb_build_object('error',sqlerrm) where id=v_run;
    return jsonb_build_object('run_id',v_run,'status','failed','error',sqlerrm);
  end;
end $fn$;

revoke all on function public.reg_generate(date,date) from public, anon, authenticated;
revoke all on function public.reg_emit(text,date,text,text,boolean,boolean,text,bigint,date,date) from public, anon, authenticated;
grant execute on function public.reg_calendar_for(text[],text,date,date) to anon, authenticated;
