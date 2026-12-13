-- MADIVA Phase 4A: First Administrator Bootstrap
-- IMPACT: creates 2 new tables (admin_bootstrap, admin_bootstrap_allow), replaces function handle_new_user(),
--         adds function admin_bootstrap_open(). No rows in existing tables are read, changed or deleted.
--         No RLS policy is changed or disabled. profiles=0 rows and auth.users=0 rows at time of writing.
-- ROLLBACK: drop function public.admin_bootstrap_open(); drop table public.admin_bootstrap, public.admin_bootstrap_allow;
--           and restore handle_new_user() to: insert into public.profiles(id,full_name,role) values (new.id, coalesce(new.raw_user_meta_data->>'full_name',''),'client');
create table if not exists public.admin_bootstrap(
  singleton boolean primary key default true check (singleton),
  user_id uuid not null,
  created_at timestamptz not null default now());
create table if not exists public.admin_bootstrap_allow(email text primary key check (email = lower(email)));
alter table public.admin_bootstrap enable row level security;
alter table public.admin_bootstrap_allow enable row level security;
revoke all on public.admin_bootstrap, public.admin_bootstrap_allow from public, anon, authenticated;
insert into public.admin_bootstrap_allow(email) values ('skjha0590@gmail.com'),('info@madiva.in') on conflict do nothing;

create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
declare v_role public.app_role := 'client';
begin
  perform pg_advisory_xact_lock(727001);
  if not exists (select 1 from public.profiles where role='admin')
     and not exists (select 1 from public.admin_bootstrap)
     and exists (select 1 from public.admin_bootstrap_allow where email = lower(new.email)) then
    insert into public.admin_bootstrap(user_id) values (new.id);
    v_role := 'admin';
  end if;
  insert into public.profiles(id, full_name, role)
  values (new.id, coalesce(new.raw_user_meta_data->>'full_name',''), v_role);
  return new;
end $$;

create or replace function public.admin_bootstrap_open() returns boolean
language sql security definer set search_path = '' stable as $$
  select not exists (select 1 from public.profiles where role='admin')
     and not exists (select 1 from public.admin_bootstrap);
$$;
revoke all on function public.admin_bootstrap_open() from public;
grant execute on function public.admin_bootstrap_open() to anon, authenticated;
