-- =========================
-- Enable extension
-- =========================
create extension if not exists "pgcrypto";

-- =========================
-- sessions
-- =========================
create table if not exists sessions (
  id uuid primary key default gen_random_uuid(),
  session_id text unique not null,
  created_at timestamptz default now()
);

-- =========================
-- trips (core)
-- =========================
create table if not exists trips (
  id uuid primary key default gen_random_uuid(),
  session_id text not null,
  title text,
  destination text,
  start_date date,
  end_date date,
  created_at timestamptz default now()
);

-- =========================
-- favorites (URL parsing)
-- =========================
create table if not exists favorites (
  id uuid primary key default gen_random_uuid(),
  trip_id uuid references trips(id) on delete cascade,
  session_id text,
  url text not null,
  title text,
  description text,
  parsed_content jsonb,
  created_at timestamptz default now()
);

-- =========================
-- trip_plans (pre-trip plan)
-- =========================
create table if not exists trip_plans (
  id uuid primary key default gen_random_uuid(),
  trip_id uuid references trips(id) on delete cascade,
  plan_content jsonb not null,
  model text,
  created_at timestamptz default now()
);

-- =========================
-- live_interactions (in-trip)
-- =========================
create table if not exists live_interactions (
  id uuid primary key default gen_random_uuid(),
  trip_id uuid references trips(id) on delete cascade,
  interaction_type text, -- voice / video / text
  input_content text,
  response_content text,
  metadata jsonb,
  created_at timestamptz default now()
);

-- =========================
-- travel_books (post-trip)
-- =========================
create table if not exists travel_books (
  id uuid primary key default gen_random_uuid(),
  trip_id uuid references trips(id) on delete cascade,
  content jsonb not null,
  generated_by text default 'gemini',
  created_at timestamptz default now()
);

-- =========================
-- (Optional) Indexes
-- =========================
create index if not exists idx_trips_session on trips(session_id);
create index if not exists idx_favorites_trip on favorites(trip_id);
create index if not exists idx_trip_plans_trip on trip_plans(trip_id);
create index if not exists idx_live_interactions_trip on live_interactions(trip_id);
create index if not exists idx_travel_books_trip on travel_books(trip_id);
