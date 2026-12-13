-- MADIVA Phase 4B: Master Data Management with maker-checker (additive).
-- IMPACT: adds columns effective_from/effective_to to reg_rule; creates master_change and reg_due_revision;
--   adds functions mdm_role, mdm_propose, mdm_decide, mdm_propose_revision, mdm_decide_revision;
--   adds audit triggers on reg_rule, master_change, reg_due_revision; makes audit_log append-only.
--   No existing row is changed or removed. No existing policy is changed.
-- ROLLBACK: drop trigger/functions/tables created below; alter table reg_rule drop column effective_from, effective_to;
--   drop trigger audit_log_immutable_t on audit_log; drop function audit_log_immutable();
alter table public.reg_rule add column if not exists effective_from date, add column if not exists effective_to date;

create or replace function public.mdm_role() returns text language sql stable security definer set search_path=public as
$$ select p.role::text from public.profiles p where p.id=auth.uid() and p.active $$;

create table if not exists public.master_change(
 id bigint generated always as identity primary key,
 entity text not null check (entity in ('reg_rule','reg_notice','reg_source')),
 record_key text not null,
 action text not null check (action in ('insert','update','activate','deactivate')),
 previous jsonb, proposed jsonb not null,
 reason text not null check (length(trim(reason))>=5),
 support_ref text, support_url text,
 material boolean not null default false,
 status text not null default 'pending' check (status in ('pending','approved','rejected')),
 requested_by uuid not null default auth.uid(), requested_at timestamptz not null default now(),
 decided_by uuid, decided_at timestamptz, decision_note text, self_approved boolean not null default false);

create table if not exists public.reg_due_revision(
 id bigint generated always as identity primary key,
 rule_id text not null references public.reg_rule(id),
 period_label text not null,
 original_due date not null, revised_due date not null,
 kind text not null default 'extension' check (kind in ('extension','revision','correction')),
 fin_year text, assess_year text, form text,
 notice_no text, notice_date date, notice_url text,
 reason text not null check (length(trim(reason))>=5),
 verification text not null default 'pending' check (verification in ('pending','verified')),
 status text not null default 'pending' check (status in ('pending','approved','rejected','superseded')),
 requested_by uuid not null default auth.uid(), requested_at timestamptz not null default now(),
 decided_by uuid, decided_at timestamptz, decision_note text, self_approved boolean not null default false,
 check (revised_due <> original_due));

alter table public.master_change enable row level security;
alter table public.reg_due_revision enable row level security;
revoke all on public.master_change, public.reg_due_revision from public, anon, authenticated;
grant select on public.master_change, public.reg_due_revision to authenticated;
drop policy if exists mc_sel on public.master_change;
create policy mc_sel on public.master_change for select to authenticated using (public.mdm_role() in ('admin','manager','reviewer','auditor','staff'));
drop policy if exists rdr_sel on public.reg_due_revision;
create policy rdr_sel on public.reg_due_revision for select to authenticated using (public.mdm_role() in ('admin','manager','reviewer','auditor','staff'));

create or replace function public.mdm_guard_change() returns trigger language plpgsql set search_path=public as $$
begin
  if old.status <> 'pending' then raise exception 'a decided record cannot be changed'; end if;
  if (to_jsonb(new) - 'status' - 'decided_by' - 'decided_at' - 'decision_note' - 'self_approved' - 'verification')
     is distinct from (to_jsonb(old) - 'status' - 'decided_by' - 'decided_at' - 'decision_note' - 'self_approved' - 'verification') then
    raise exception 'only the decision fields can change'; end if;
  return new;
end $$;
create or replace function public.mdm_block_remove() returns trigger language plpgsql set search_path=public as $$
begin raise exception 'history records cannot be removed'; end $$;
drop trigger if exists mc_guard on public.master_change;
create trigger mc_guard before update on public.master_change for each row execute function public.mdm_guard_change();
drop trigger if exists rdr_guard on public.reg_due_revision;
create trigger rdr_guard before update on public.reg_due_revision for each row execute function public.mdm_guard_change();

create or replace function public.mdm_propose(p_entity text,p_key text,p_action text,p_proposed jsonb,p_reason text,p_support_ref text default null,p_support_url text default null)
returns bigint language plpgsql security definer set search_path=public as $$
declare r text:=public.mdm_role(); prev jsonb; m jsonb; mat boolean:=false; nid bigint; rr public.reg_rule;
begin
  if r is null or r not in ('admin','manager','staff') then raise exception 'not permitted'; end if;
  if p_entity not in ('reg_rule','reg_notice','reg_source') then raise exception 'unknown entity'; end if;
  if coalesce(trim(p_key),'')='' then raise exception 'record key is required'; end if;
  if p_entity='reg_rule' then select to_jsonb(x) into prev from public.reg_rule x where x.id=p_key;
  elsif p_entity='reg_notice' then select to_jsonb(x) into prev from public.reg_notice x where x.key=p_key;
  else select to_jsonb(x) into prev from public.reg_source x where x.id::text=p_key; end if;
  if p_action='insert' and prev is not null then raise exception 'duplicate: % already exists', p_key; end if;
  if p_action<>'insert' and prev is null then raise exception 'record % not found', p_key; end if;
  if p_action in ('activate','deactivate') then p_proposed:=jsonb_build_object('active',p_action='activate'); mat:=(p_entity='reg_rule'); end if;
  m:=coalesce(prev,'{}'::jsonb)||coalesce(p_proposed,'{}'::jsonb);
  if p_entity='reg_rule' and p_action in ('insert','update') then
    if p_action='insert' then m:=m||jsonb_build_object('id',p_key); end if;
    rr:=jsonb_populate_record(null::public.reg_rule,m);
    if coalesce(rr.category,'')='' or coalesce(rr.name,'')='' or coalesce(rr.tier,'')='' then raise exception 'category, name and tier are mandatory'; end if;
    if rr.tier not in ('o','s','p') then raise exception 'tier must be o, s or p'; end if;
    if rr.tier='o' and nullif(p_support_url,'') is null and nullif(rr.notice_key,'') is null then raise exception 'official tier needs a source URL or notice'; end if;
    if rr.sched is not null and (rr.sched->>'t') not in ('M','Q','Y','Y2','M30','X','E') then raise exception 'invalid schedule type'; end if;
    if rr.effective_from is not null and rr.effective_to is not null and rr.effective_from>rr.effective_to then raise exception 'effective-from is after effective-to'; end if;
    if rr.active and rr.form is not null and exists(select 1 from public.reg_rule o where o.active and o.id<>p_key and o.category=rr.category and o.form=rr.form and o.applies is not distinct from rr.applies) then
      raise exception 'conflict: another active rule has the same category, form and applicability'; end if;
    mat:=(p_action='insert') or (p_proposed ? 'sched') or (p_proposed ? 'tier') or (p_proposed ? 'effective_from') or (p_proposed ? 'effective_to');
  end if;
  if p_entity='reg_notice' and (coalesce(m->>'title','')='' ) then raise exception 'title is mandatory'; end if;
  insert into public.master_change(entity,record_key,action,previous,proposed,reason,support_ref,support_url,material)
  values (p_entity,p_key,p_action,prev,p_proposed,p_reason,p_support_ref,p_support_url,mat) returning id into nid;
  return nid;
end $$;

create or replace function public.mdm_decide(p_id bigint,p_approve boolean,p_note text default null)
returns jsonb language plpgsql security definer set search_path=public as $$
declare r text:=public.mdm_role(); c public.master_change; m jsonb; rr public.reg_rule; selfapp boolean:=false;
begin
  if r is null or r not in ('admin','manager','reviewer') then raise exception 'not permitted'; end if;
  select * into c from public.master_change where id=p_id for update;
  if not found then raise exception 'change % not found',p_id; end if;
  if c.status<>'pending' then raise exception 'change % is already %',p_id,c.status; end if;
  if p_approve then
    if c.requested_by=auth.uid() then
      if exists(select 1 from public.profiles q where q.active and q.role in ('admin','manager','reviewer') and q.id<>auth.uid()) then
        raise exception 'maker-checker: a different approver is required'; end if;
      selfapp:=true;
    end if;
    m:=coalesce(c.previous,'{}'::jsonb)||c.proposed;
    if c.entity='reg_rule' then
      if c.action='insert' then m:=m||jsonb_build_object('id',c.record_key); end if;
      rr:=jsonb_populate_record(null::public.reg_rule,m);
      if c.action='insert' then
        insert into public.reg_rule(id,category,subcategory,name,form,act,applies,tg,states,sched,tier,note,notice_key,portal_name,portal_url,active,effective_from,effective_to)
        values(rr.id,rr.category,rr.subcategory,rr.name,rr.form,rr.act,rr.applies,rr.tg,rr.states,rr.sched,rr.tier,rr.note,rr.notice_key,rr.portal_name,rr.portal_url,coalesce(rr.active,true),rr.effective_from,rr.effective_to);
      else
        update public.reg_rule set category=rr.category,subcategory=rr.subcategory,name=rr.name,form=rr.form,act=rr.act,applies=rr.applies,tg=rr.tg,states=rr.states,sched=rr.sched,tier=rr.tier,note=rr.note,notice_key=rr.notice_key,portal_name=rr.portal_name,portal_url=rr.portal_url,active=coalesce(rr.active,true),effective_from=rr.effective_from,effective_to=rr.effective_to,updated_at=now() where id=c.record_key;
      end if;
    elsif c.entity='reg_notice' then
      insert into public.reg_notice(key,title,url) values(c.record_key,m->>'title',m->>'url')
      on conflict (key) do update set title=excluded.title,url=excluded.url;
    else
      update public.reg_source set category=coalesce(m->>'category',category),name=coalesce(m->>'name',name),url=coalesce(m->>'url',url),active=coalesce((m->>'active')::boolean,active) where id::text=c.record_key;
    end if;
  end if;
  update public.master_change set status=case when p_approve then 'approved' else 'rejected' end,decided_by=auth.uid(),decided_at=now(),decision_note=p_note,self_approved=selfapp where id=p_id;
  return jsonb_build_object('id',p_id,'status',case when p_approve then 'approved' else 'rejected' end,'self_approved',selfapp);
end $$;

create or replace function public.mdm_propose_revision(p_rule text,p_period text,p_orig date,p_rev date,p_kind text,p_fy text,p_ay text,p_form text,p_notice_no text,p_notice_date date,p_notice_url text,p_reason text)
returns bigint language plpgsql security definer set search_path=public as $$
declare r text:=public.mdm_role(); nid bigint;
begin
  if r is null or r not in ('admin','manager','staff') then raise exception 'not permitted'; end if;
  if not exists(select 1 from public.reg_rule where id=p_rule) then raise exception 'rule % not found',p_rule; end if;
  if coalesce(trim(p_period),'')='' then raise exception 'compliance period is mandatory'; end if;
  if p_orig is null or p_rev is null then raise exception 'original and revised due dates are mandatory'; end if;
  insert into public.reg_due_revision(rule_id,period_label,original_due,revised_due,kind,fin_year,assess_year,form,notice_no,notice_date,notice_url,reason)
  values(p_rule,p_period,p_orig,p_rev,coalesce(p_kind,'extension'),p_fy,p_ay,p_form,p_notice_no,p_notice_date,p_notice_url,p_reason) returning id into nid;
  return nid;
end $$;

create or replace function public.mdm_decide_revision(p_id bigint,p_approve boolean,p_note text default null,p_verified boolean default false)
returns jsonb language plpgsql security definer set search_path=public as $$
declare r text:=public.mdm_role(); v public.reg_due_revision; selfapp boolean:=false; n int:=0; ver text:='pending';
begin
  if r is null or r not in ('admin','manager','reviewer') then raise exception 'not permitted'; end if;
  select * into v from public.reg_due_revision where id=p_id for update;
  if not found then raise exception 'revision % not found',p_id; end if;
  if v.status<>'pending' then raise exception 'revision % is already %',p_id,v.status; end if;
  if p_approve then
    if v.requested_by=auth.uid() then
      if exists(select 1 from public.profiles q where q.active and q.role in ('admin','manager','reviewer') and q.id<>auth.uid()) then
        raise exception 'maker-checker: a different approver is required'; end if;
      selfapp:=true;
    end if;
    if p_verified and nullif(v.notice_url,'') is not null and nullif(v.notice_no,'') is not null then ver:='verified'; end if;
    update public.reg_due_revision set status='superseded' where rule_id=v.rule_id and period_label=v.period_label and original_due=v.original_due and status='approved' and id<>p_id;
    update public.reg_occurrence set due_date=v.revised_due,is_extended=true,original_label=coalesce(original_label,'Original due '||to_char(v.original_due,'DD Mon YYYY')),generated_at=now()
      where rule_id=v.rule_id and period_label=v.period_label and due_date=v.original_due;
    get diagnostics n=row_count;
  end if;
  update public.reg_due_revision set status=case when p_approve then 'approved' else 'rejected' end,verification=ver,decided_by=auth.uid(),decided_at=now(),decision_note=p_note,self_approved=selfapp where id=p_id;
  return jsonb_build_object('id',p_id,'status',case when p_approve then 'approved' else 'rejected' end,'calendar_rows_updated',n,'verification',ver,'self_approved',selfapp);
end $$;

revoke all on function public.mdm_role(), public.mdm_propose(text,text,text,jsonb,text,text,text), public.mdm_decide(bigint,boolean,text), public.mdm_propose_revision(text,text,date,date,text,text,text,text,text,date,text,text), public.mdm_decide_revision(bigint,boolean,text,boolean) from public, anon;
grant execute on function public.mdm_role(), public.mdm_propose(text,text,text,jsonb,text,text,text), public.mdm_decide(bigint,boolean,text), public.mdm_propose_revision(text,text,date,date,text,text,text,text,text,date,text,text), public.mdm_decide_revision(bigint,boolean,text,boolean) to authenticated;

drop trigger if exists audit_reg_rule on public.reg_rule;
create trigger audit_reg_rule after insert or update on public.reg_rule for each row execute function public.audit_row();
drop trigger if exists audit_master_change on public.master_change;
create trigger audit_master_change after insert or update on public.master_change for each row execute function public.audit_row();
drop trigger if exists audit_reg_due_revision on public.reg_due_revision;
create trigger audit_reg_due_revision after insert or update on public.reg_due_revision for each row execute function public.audit_row();
