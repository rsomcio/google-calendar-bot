import os.path
import datetime
import pandas as pd
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

def main():
    """Shows basic usage of the Google Calendar API."""
    creds = None

    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('calendar', 'v3', credentials=creds)

    # --- Configuration ---
    calendar_id = 'primary' # 'primary' is your main calendar
    max_results = 200 # Adjust as needed

    # Get current time in ISO format for the API
    now = datetime.datetime.utcnow().isoformat() + 'Z'

    print(f"Fetching upcoming {max_results} events...")

    events_result = service.events().list(
        calendarId=calendar_id,
        timeMin=now,
        maxResults=max_results,
        singleEvents=True, # Expands recurring events into individual instances
        orderBy='startTime'
    ).execute()

    events = events_result.get('items', [])

    if not events:
        print('No upcoming events found.')
        return

    # --- Process Data for CSV ---
    event_list = []

    for event in events:
        # Handling start/end times (All-day events use 'date', others use 'dateTime')
        start = event['start'].get('dateTime', event['start'].get('date'))
        end = event['end'].get('dateTime', event['end'].get('date'))

        event_data = {
            'Summary': event.get('summary', 'No Title'),
            'Start Time': start,
            'End Time': end,
            'Location': event.get('location', ''),
            'Description': event.get('description', ''),
            'Link': event.get('htmlLink', '')
        }
        event_list.append(event_data)

    # --- Export to CSV using Pandas ---
    df = pd.DataFrame(event_list)

    # Optional: Clean up formatting if desired
    # df['Start Time'] = pd.to_datetime(df['Start Time'])

    filename = 'my_calendar_data.csv'
    df.to_csv(filename, index=False)

    print(f"Successfully exported {len(event_list)} events to {filename}")

if __name__ == '__main__':
    main()
