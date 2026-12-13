-- Phase 7: mobile number is ordinary optional contact information. No mobile verification step.
-- client_account.mobile_status is left in place (unused, not shown, not set by any application path) so no data is dropped.
create or replace function public.ca_register_profile(p_name text,p_mobile text,p_consent boolean) returns jsonb
language plpgsql security definer set search_path=public as $$
declare uid uuid:=auth.uid(); em text; ok timestamptz; mob text;
begin
 if uid is null then raise exception 'sign in required'; end if;
 select email,email_confirmed_at into em,ok from auth.users where id=uid;
 if ok is null then raise exception 'email is not verified yet'; end if;
 if coalesce(trim(p_name),'')='' then raise exception 'full name is required'; end if;
 if p_consent is not true then raise exception 'privacy consent is required'; end if;
 mob:=regexp_replace(coalesce(p_mobile,''),'[\s\-]','','g'); mob:=regexp_replace(mob,'^(\+91|91|0)(?=[6-9][0-9]{9}$)','');
 if mob<>'' and mob !~ '^[6-9][0-9]{9}$' then raise exception 'mobile must be a 10-digit Indian number or left blank'; end if;
 insert into public.client_account(id,full_name,email,mobile,consent_version)
  values(uid,trim(p_name),em,nullif(mob,''),'privacy-v1')
  on conflict (id) do update set full_name=excluded.full_name, mobile=coalesce(nullif(excluded.mobile,''),public.client_account.mobile);
 update public.profiles set full_name=trim(p_name) where id=uid;
 return jsonb_build_object('ok',true);
end $$;
revoke all on function public.ca_register_profile(text,text,boolean) from public, anon;
grant execute on function public.ca_register_profile(text,text,boolean) to authenticated;

-- phase7b: unverified email returns {ok:false,pending:'email_verification'} instead of raising; consent_at recorded explicitly;
-- input errors carry SQLSTATE 22023, no session 28000. Owner postgres, SECURITY DEFINER, search_path=public, EXECUTE: authenticated only.
-- (Final function body is the one applied as migration phase7b_register_profile_unverified_soft.)
