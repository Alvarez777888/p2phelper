create table public.deals (
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  data jsonb not null,
  created_at timestamptz not null default now()
);
alter table public.deals enable row level security;
grant select, insert, delete on public.deals to authenticated;
create policy "own deals select" on public.deals for select to authenticated using (user_id = auth.uid());
create policy "own deals insert" on public.deals for insert to authenticated with check (user_id = auth.uid());
create policy "own deals delete" on public.deals for delete to authenticated using (user_id = auth.uid());
