-- phase10a: admin confirmation workflow for compliance master; client assignment
alter table public.compliance_master
 add column if not exists verification_status text not null default 'pending',
 add column if not exists verified_by uuid,
 add column if not exists verified_at timestamptz,
 add column if not exists source_url text,
 add column if not exists legal_ref text,
 add column if not exists effective_from date,
 add column if not exists required_docs text,
 add column if not exists remind_days int[] not null default '{15,7,3,1,0}',
 add column if not exists admin_note text;
alter table public.compliance_master add constraint cm_vstatus_chk check (verification_status in ('pending','verified','rejected','correction_requested','inactive'));
update public.compliance_master set active=false where verification_status='pending';

create or replace function public.cm_guard() returns trigger language plpgsql set search_path=public as $f$
declare rpc boolean := coalesce(current_setting('app.cm_rpc',true),'')='1';
begin
 if tg_op='INSERT' then new.verification_status:='pending'; new.active:=false; new.verified_by:=null; new.verified_at:=null; return new; end if;
 if not rpc then
  if old.verification_status='verified' and (new.source_url is distinct from old.source_url or new.legal_ref is distinct from old.legal_ref or new.effective_from is distinct from old.effective_from or new.frequency is distinct from old.frequency or new.applies_to is distinct from old.applies_to or new.name is distinct from old.name or new.category is distinct from old.category) then
    new.verification_status:='pending'; new.active:=false; new.verified_by:=null; new.verified_at:=null;
  elsif new.verification_status is distinct from old.verification_status or (new.active and not old.active) or new.verified_by is distinct from old.verified_by or new.verified_at is distinct from old.verified_at then
    raise exception 'Compliance status can only be changed through the admin confirmation workflow';
  end if;
 end if;
 if new.active and new.verification_status<>'verified' then raise exception 'Only a verified compliance can be active'; end if;
 return new;
end $f$;
create trigger cm_guard_t before insert or update on public.compliance_master for each row execute function public.cm_guard();
do $x$ begin if not exists (select 1 from pg_trigger where tgrelid='public.compliance_master'::regclass and tgname='audit_cm') then create trigger audit_cm after insert or update on public.compliance_master for each row execute function public.audit_row(); end if; end $x$;

create table public.compliance_review(
 id bigint generated always as identity primary key,
 compliance_id integer not null references public.compliance_master(id),
 at timestamptz not null default now(), actor uuid, action text not null, from_status text, to_status text, note text);
alter table public.compliance_review enable row level security;
create policy cr_sel on public.compliance_review for select using (public.mdm_role() in ('admin','manager','reviewer'));
revoke all on public.compliance_review from anon, authenticated;
grant select on public.compliance_review to authenticated;

create table public.client_compliance_assignment(
 id uuid primary key default gen_random_uuid(),
 client_id uuid not null references public.clients(id),
 compliance_id integer not null references public.compliance_master(id),
 status text not null default 'active' check (status in ('active','removed')),
 frequency_override text check (frequency_override in ('monthly','quarterly','annual','event','one_time')),
 remind_days int[], responsible_staff uuid,
 source text not null default 'manual' check (source in ('auto','manual')),
 note text, assigned_by uuid, assigned_at timestamptz not null default now(),
 unique (client_id, compliance_id));
alter table public.client_compliance_assignment enable row level security;
create policy cca_sel on public.client_compliance_assignment for select using (public.can_access_client(client_id));
revoke all on public.client_compliance_assignment from anon, authenticated;
grant select on public.client_compliance_assignment to authenticated;
create trigger audit_cca after insert or update on public.client_compliance_assignment for each row execute function public.audit_row();

create or replace function public.cm_applicable(p_client uuid,p_cm integer) returns text language plpgsql stable security definer set search_path=public as $f$
declare m public.compliance_master%rowtype; c jsonb; x jsonb; f text; v text; note text;
begin
 select * into m from public.compliance_master where id=p_cm;
 if not found then return 'no'; end if;
 select to_jsonb(cl) into c from public.clients cl where cl.id=p_client;
 select to_jsonb(e) into x from public.client_extra e where e.client_id=p_client;
 if m.state_specific then return 'manual'; end if;
 note:=coalesce(m.applies_to->>'note','');
 f:=m.applies_to->>'flag';
 if f is not null then
  v:=lower(coalesce(c->>f, x->>f, c->>replace(replace(f,'tds_applicable','tds_tcs_applicable'),'mca_applicable','mca_roc_applicable'), x->>replace(replace(f,'tds_applicable','tds_tcs_applicable'),'mca_applicable','mca_roc_applicable'),''));
  if v in ('yes','y','true','t','applicable') then return case when note ~* 'verif|only' then 'verify' else 'yes' end; end if;
  return 'no';
 end if;
 if jsonb_typeof(m.applies_to->'constitution')='array' then
  if jsonb_exists(m.applies_to->'constitution', coalesce(c->>'constitution','')) then return case when note ~* 'verif' then 'verify' else 'yes' end; end if;
  return 'no';
 end if;
 return 'manual';
end $f$;
revoke execute on function public.cm_applicable(uuid,integer) from public, anon, authenticated;

create or replace function public.cm_auto_assign(p_cm integer) returns integer language plpgsql security definer set search_path=public as $f$
declare n integer:=0; r record; k integer;
begin
 for r in select id from public.clients where status='active' loop
  if public.cm_applicable(r.id,p_cm)='yes' then
   insert into public.client_compliance_assignment(client_id,compliance_id,source,assigned_by) values (r.id,p_cm,'auto',auth.uid()) on conflict (client_id,compliance_id) do nothing;
   get diagnostics k = row_count; n:=n+k;
  end if;
 end loop;
 return n;
end $f$;
revoke execute on function public.cm_auto_assign(integer) from public, anon, authenticated;

create or replace function public.cm_action(p_id integer,p_action text,p_note text default null) returns jsonb language plpgsql security definer set search_path=public as $f$
declare r public.compliance_master%rowtype; ns text; na boolean; n integer:=0;
begin
 if not public.is_admin() then raise exception 'Administrator access required'; end if;
 select * into r from public.compliance_master where id=p_id for update;
 if not found then raise exception 'Compliance not found'; end if;
 if p_action='confirm' then
  if coalesce(trim(r.source_url),'')='' or coalesce(trim(r.legal_ref),'')='' or r.effective_from is null then raise exception 'Source URL, Act/Section reference and effective date are required before confirmation'; end if;
  ns:='verified'; na:=true;
 elsif p_action in ('reject','correction','deactivate') then
  if p_action<>'deactivate' and length(coalesce(trim(p_note),''))<5 then raise exception 'A reason of at least 5 characters is required'; end if;
  ns:=case p_action when 'reject' then 'rejected' when 'correction' then 'correction_requested' else 'inactive' end; na:=false;
 else raise exception 'Unknown action'; end if;
 perform set_config('app.cm_rpc','1',true);
 update public.compliance_master set verification_status=ns, active=na,
   verified_by=case when ns='verified' then auth.uid() else verified_by end,
   verified_at=case when ns='verified' then now() else verified_at end, admin_note=p_note where id=p_id;
 perform set_config('app.cm_rpc','',true);
 insert into public.compliance_review(compliance_id,actor,action,from_status,to_status,note) values (p_id,auth.uid(),p_action,r.verification_status,ns,p_note);
 if ns='verified' then n:=public.cm_auto_assign(p_id); end if;
 return jsonb_build_object('status',ns,'auto_assigned',n);
end $f$;
revoke execute on function public.cm_action(integer,text,text) from public, anon;
grant execute on function public.cm_action(integer,text,text) to authenticated;

create or replace function public.assign_suggest(p_client uuid) returns table(compliance_id integer,code text,name text,category text,suggestion text,assigned boolean) language plpgsql stable security definer set search_path=public as $f$
begin
 if public.mdm_role() not in ('admin','manager') then raise exception 'Not authorised'; end if;
 return query select m.id,m.code,m.name,m.category,public.cm_applicable(p_client,m.id),
   exists(select 1 from public.client_compliance_assignment a where a.client_id=p_client and a.compliance_id=m.id and a.status='active')
   from public.compliance_master m where m.verification_status='verified' and m.active order by m.category,m.name;
end $f$;
revoke execute on function public.assign_suggest(uuid) from public, anon;
grant execute on function public.assign_suggest(uuid) to authenticated;

create or replace function public.assign_compliance(p_client uuid,p_ids integer[],p_staff uuid default null) returns integer language plpgsql security definer set search_path=public as $f$
declare n integer:=0; i integer; k integer;
begin
 if public.mdm_role() not in ('admin','manager') then raise exception 'Not authorised'; end if;
 foreach i in array p_ids loop
  if exists(select 1 from public.compliance_master where id=i and verification_status='verified' and active) then
   insert into public.client_compliance_assignment(client_id,compliance_id,source,assigned_by,responsible_staff) values (p_client,i,'manual',auth.uid(),p_staff)
   on conflict (client_id,compliance_id) do update set status='active', responsible_staff=coalesce(excluded.responsible_staff,client_compliance_assignment.responsible_staff), assigned_by=auth.uid();
   n:=n+1;
  end if;
 end loop;
 return n;
end $f$;
revoke execute on function public.assign_compliance(uuid,integer[],uuid) from public, anon;
grant execute on function public.assign_compliance(uuid,integer[],uuid) to authenticated;

create or replace function public.unassign_compliance(p_client uuid,p_ids integer[],p_note text default null) returns integer language plpgsql security definer set search_path=public as $f$
declare n integer;
begin
 if public.mdm_role() not in ('admin','manager') then raise exception 'Not authorised'; end if;
 update public.client_compliance_assignment set status='removed', note=p_note where client_id=p_client and compliance_id=any(p_ids) and status='active';
 get diagnostics n = row_count; return n;
end $f$;
revoke execute on function public.unassign_compliance(uuid,integer[],text) from public, anon;
grant execute on function public.unassign_compliance(uuid,integer[],text) to authenticated;

create or replace function public.set_assignment_schedule(p_client uuid,p_cm integer,p_days int[],p_freq text,p_staff uuid) returns void language plpgsql security definer set search_path=public as $f$
begin
 if public.mdm_role() not in ('admin','manager') then raise exception 'Not authorised'; end if;
 if p_days is not null and exists(select 1 from unnest(p_days) d where d<0 or d>90) then raise exception 'Reminder days must be between 0 and 90'; end if;
 update public.client_compliance_assignment set remind_days=p_days, frequency_override=p_freq, responsible_staff=p_staff where client_id=p_client and compliance_id=p_cm and status='active';
end $f$;
revoke execute on function public.set_assignment_schedule(uuid,integer,int[],text,uuid) from public, anon;
grant execute on function public.set_assignment_schedule(uuid,integer,int[],text,uuid) to authenticated;
