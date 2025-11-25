import datetime

import pandas as pd
from google.oauth2 import service_account
from googleapiclient.discovery import build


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

    if not events:
        return None

    # 3. PROCESS DATA
    event_list = []
    for event in events:
        start = event["start"].get("dateTime", event["start"].get("date"))
        end = event["end"].get("dateTime", event["end"].get("date"))

        event_list.append(
            {
                "Event Title": event.get("summary", "No Title"),
                "Start": start,
                "End": end,
                "Description": event.get("description", ""),
                "Location": event.get("location", ""),
            }
        )

    # 4. EXPORT TO CSV STRING
    # Instead of saving to a file, we return a CSV string
    # so your web app can serve it directly to the user.
    df = pd.DataFrame(event_list)
    csv_string = df.to_csv(index=False)

    return csv_string


# For testing purposes only:
if __name__ == "__main__":
    print(get_calendar_data_as_csv())
