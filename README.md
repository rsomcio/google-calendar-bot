# Google Calendar Export Tool

Export Google Calendar events to CSV format using Python.

## Features

- Export personal calendar events (OAuth 2.0)
- Export shared calendar events (Service Account)
- CSV output with event details

## Setup

1. **Install dependencies:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Configure credentials:**

For personal calendar (OAuth):
- Create OAuth credentials in [Google Cloud Console](https://console.cloud.google.com/)
- Enable Google Calendar API
- Download credentials and save as `credentials.json`

For shared calendar (Service Account):
- Create Service Account in [Google Cloud Console](https://console.cloud.google.com/)
- Download key and save as `service_account.json`
- Share target calendar with service account email
- Update calendar ID in `calendar_service.py` line 16

## Usage

**Personal calendar:**
```bash
python export_calendar.py
```
Exports to `my_calendar_data.csv`

**Shared calendar:**
```bash
python calendar_service.py
```
Returns CSV string to stdout

## Files

- `export_calendar.py` - OAuth user authentication script
- `calendar_service.py` - Service account authentication script
- `credentials.json.example` - Template for OAuth credentials
- `service_account.json.example` - Template for service account key

## Security

Never commit these files:
- `credentials.json`
- `service_account.json`
- `token.json`
- `*.csv`

They are already in `.gitignore`.
