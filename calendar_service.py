import datetime
import os

import pandas as pd
import psycopg2
from dotenv import load_dotenv
from google.oauth2 import service_account
from googleapiclient.discovery import build
from psycopg2.extras import execute_values

load_dotenv()


def get_calendar_data_as_csv():
    # 1. AUTHENTICATION
    # Path to the JSON key file you downloaded
    SERVICE_ACCOUNT_FILE = "service_account.json"

    # Specific ID of the calendar you want to read.
    # CRITICAL: Do NOT use 'primary'. Service accounts have their own empty 'primary' calendar.
    # Use the ID you found in "Integrate calendar" settings.
    CALENDAR_ID = "rmprovisionsco@gmail.com"

    SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]

    # Authenticate using the Service Account file
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES
    )

    service = build("calendar", "v3", credentials=creds)

    # 2. FETCH EVENTS
    # Fetch events from now until the future (or customize your range)
    now = datetime.datetime.utcnow().isoformat() + "Z"

    print(f"Fetching events from {CALENDAR_ID}...")

    events_result = (
        service.events()
        .list(
            calendarId=CALENDAR_ID,
            timeMin=now,
            maxResults=50,
            singleEvents=True,
            orderBy="startTime",
        )
        .execute()
    )

    events = events_result.get("items", [])

    # 4. SYNC TO DATABASE
    conn = psycopg2.connect(
        dbname=os.environ.get("PG_DB", "postgres_db_q5ox"),
        user=os.environ.get("PG_USER", "postgres_db_q5ox_user"),
        password=os.environ.get("PG_PASSWORD"),
        host=os.environ.get("PG_HOST", "dpg-d92r1c1kh4rs738ujlog-a.oregon-postgres.render.com"),
        port=os.environ.get("PG_PORT", "5432"),
    )
    cur = conn.cursor()

    # Reset all currently active events to inactive before the sync
    cur.execute("UPDATE calendar_events SET is_active = false")

    for event in events:
        print(event)
        start = event["start"].get("dateTime", event["start"].get("date"))
        end = event["end"].get("dateTime", event["end"].get("date"))

        # Ensure start and end have seconds if only YYYY-MM-DD
        if len(start) == 10:
            start += "T00:00:00Z"
        if len(end) == 10:
            end += "T00:00:00Z"

        gid = event.get("id")
        title = event.get("summary", "No Title")
        desc = event.get("description", "")
        loc = event.get("location", "")

        # Use UPSERT: insert if new, update if exists
        query = """
            INSERT INTO calendar_events (title, description, location, time_range, google_event_id, is_active)
            VALUES (%s, %s, %s, tstzrange(%s, %s), %s, true)
            ON CONFLICT (google_event_id) DO UPDATE SET
                title = EXCLUDED.title,
                description = EXCLUDED.description,
                location = EXCLUDED.location,
                time_range = EXCLUDED.time_range,
                is_active = true;
        """
        try:
            cur.execute(query, (title, desc, loc, start, end, gid))
        except psycopg2.errors.ExclusionViolation:
            conn.rollback()
            print(f"Skipping overlapping event: {title} ({start} - {end})")
            continue
        except Exception as e:
            conn.rollback()
            print(f"Error syncing event {title}: {e}")
            cur = conn.cursor()  # Restart cursor after rollback

    conn.commit()
    cur.close()
    conn.close()
    print("Sync complete.")
    return None


# For testing purposes only:
if __name__ == "__main__":
    get_calendar_data_as_csv()
