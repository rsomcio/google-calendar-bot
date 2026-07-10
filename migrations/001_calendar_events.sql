-- 001_calendar_events.sql
-- Replicates the calendar_events schema from local goodboy DB to Render Postgres.
-- Source: \d+ calendar_events on local goodboy (PG 18.4)
-- Scope: calendar_events table only (bookings table not included in this migration).

CREATE TABLE IF NOT EXISTS calendar_events (
    event_id        integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title           text        NOT NULL,
    description     text,
    location        text,
    capacity        integer     NOT NULL DEFAULT 1,
    time_range      tstzrange   NOT NULL,
    google_event_id text,
    is_active       boolean     DEFAULT true
);

-- Unique constraint on google_event_id (used by UPSERT ON CONFLICT in calendar_service.py)
ALTER TABLE calendar_events
    ADD CONSTRAINT calendar_events_google_event_id_key UNIQUE (google_event_id);
