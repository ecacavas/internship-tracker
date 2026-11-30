create table if not exists public.applications (
  user_id uuid not null references auth.users(id) on delete cascade,
  listing_id text not null,
  status text not null default 'Interested'
    check (status in ('Interested','Applied','Interviewing','Closed')),
  next_step text not null default '' check (length(next_step) <= 1000),
  primary key (user_id, listing_id)
);
alter table public.applications enable row level security;
drop policy if exists "Own applications" on public.applications;
create policy "Own applications" on public.applications
  for all to authenticated
  using ((select auth.uid()) = user_id)
  with check ((select auth.uid()) = user_id);
revoke all on public.applications from anon;
grant select, insert, update, delete on public.applications to authenticated;
