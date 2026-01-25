-- WARNING: This schema is for context only and is not meant to be run.
-- Table order and constraints may not be valid for execution.

CREATE TABLE public.favorites (
  id uuid NOT NULL DEFAULT gen_random_uuid(),
  url text NOT NULL,
  parsed_content jsonb,
  created_at timestamp with time zone DEFAULT now(),
  title text,
  description text,
  CONSTRAINT favorites_pkey PRIMARY KEY (id)
);
CREATE TABLE public.live_interactions (
  id uuid NOT NULL DEFAULT gen_random_uuid(),
  trip_id uuid,
  interaction_type text,
  input_content text,
  response_content text,
  metadata jsonb,
  created_at timestamp with time zone DEFAULT now(),
  CONSTRAINT live_interactions_pkey PRIMARY KEY (id),
  CONSTRAINT live_interactions_trip_id_fkey FOREIGN KEY (trip_id) REFERENCES public.trips(id)
);
CREATE TABLE public.travel_books (
  id uuid NOT NULL DEFAULT gen_random_uuid(),
  trip_id uuid,
  content jsonb NOT NULL,
  generated_by text DEFAULT 'gemini'::text,
  created_at timestamp with time zone DEFAULT now(),
  CONSTRAINT travel_books_pkey PRIMARY KEY (id),
  CONSTRAINT travel_books_trip_id_fkey FOREIGN KEY (trip_id) REFERENCES public.trips(id)
);
CREATE TABLE public.trip_plans (
  id uuid NOT NULL DEFAULT gen_random_uuid(),
  trip_id uuid,
  plan_content jsonb NOT NULL,
  model text,
  created_at timestamp with time zone DEFAULT now(),
  CONSTRAINT trip_plans_pkey PRIMARY KEY (id),
  CONSTRAINT trip_plans_trip_id_fkey FOREIGN KEY (trip_id) REFERENCES public.trips(id)
);
CREATE TABLE public.trips (
  id uuid NOT NULL DEFAULT gen_random_uuid(),
  title text,
  destination text,
  start_date date,
  end_date date,
  created_at timestamp with time zone DEFAULT now(),
  CONSTRAINT trips_pkey PRIMARY KEY (id)
);