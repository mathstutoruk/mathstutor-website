-- mathstutor.co.uk: question packs for students who pay for a class.
-- Run once in Supabase > SQL Editor, after supabase-setup.sql. Safe to run again.
--
-- To give a student access: Table Editor > class_access > Insert row.
--   email       the email the STUDENT registered (or will register) with
--   class       pick from the list
--   paid_until  last day of access, or leave empty for no end date
-- To stop access: delete the row, or set paid_until to a past date.

do $$ begin
  create type public.class_name as enum
    ('GCSE Maths','GCSE Further Maths','A-level Maths','A-level Further Maths','IB Maths');
exception when duplicate_object then null; end $$;

create table if not exists public.class_access (
  email       text not null,
  class       public.class_name not null,
  paid_until  date,
  added_at    timestamptz not null default now(),
  primary key (email, class)
);

-- Only you (through the Supabase dashboard) can see or change this table.
alter table public.class_access enable row level security;
revoke all on public.class_access from anon, authenticated;

-- The classes the logged-in person can use: their own, or (for a parent)
-- those of the students they have linked. Emails must be confirmed.
create or replace function public.my_classes()
returns setof text language sql stable security definer set search_path = '' as $$
  select distinct a.class::text
  from public.class_access a
  join auth.users u on lower(u.email) = lower(trim(a.email)) and u.email_confirmed_at is not null
  where (a.paid_until is null or a.paid_until >= (now() at time zone 'Europe/London')::date)
    and (u.id = (select auth.uid())
         or u.id in (select l.student_id from public.parent_links l where l.parent_id = (select auth.uid())));
$$;

-- Which class a pack belongs to, worked out from its file name.
create or replace function public.pack_class(file text)
returns text language sql immutable set search_path = '' as $$
  select case
    when file like 'ib-%' then 'IB Maths'
    when file ~ '(level-2-|additional-maths|gcse-further-maths)' then 'GCSE Further Maths'
    when file ~ '(a-level|ial)-further-maths' then 'A-level Further Maths'
    when file ~ '(a-level|ial)-maths' then 'A-level Maths'
    when file like '%gcse-maths%' then 'GCSE Maths'
  end;
$$;

revoke all on function public.my_classes() from public, anon;
grant execute on function public.my_classes() to authenticated;
grant execute on function public.pack_class(text) to authenticated;

-- Private storage for the locked PDFs (upload them straight into this bucket, no folders).
insert into storage.buckets (id, name, public) values ('packs', 'packs', false)
on conflict (id) do update set public = false;

drop policy if exists "paying students read their packs" on storage.objects;
create policy "paying students read their packs" on storage.objects
  for select to authenticated
  using (bucket_id = 'packs' and public.pack_class(name) in (select public.my_classes()));
