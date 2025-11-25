### Google Cloud Setup w/ OAuth (One-Time Setup)

Before writing Python, you must authorize your script to access your data.

1.  Go to the **[Google Cloud Console](https://console.cloud.google.com/)**.
2.  **Create a Project** (e.g., "Calendar Export").
3.  **Enable the API:**
      * Go to "APIs & Services" \> "Library".
      * Search for "Google Calendar API" and click **Enable**.
4.  **Configure Consent Screen:**
      * Go to "OAuth consent screen".
      * Select **External** (unless you have a G-Suite workspace organization).
      * Fill in the App Name and Support Email.
      * Add User: Add your own email address to the "Test Users" list (crucial, or it won't work).
5.  **Create Credentials:**
      * Go to "Credentials" \> "Create Credentials" \> **OAuth client ID**.
      * Application type: **Desktop App**.
      * Download the JSON file, rename it to `credentials.json`, and place it in your project folder.

-----

### Code: calendar_service.py

**Install dependencies:**

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib pandas
```

-----

### Workflow

1.  **Authentication (`token.json`):** The first time you run this, a browser window will pop up asking you to allow the app to view your calendar. It then saves a `token.json` file. Subsequent runs will use this file and won't require manual login.
2.  **`singleEvents=True`:** This is a crucial parameter. Without it, a recurring event (like a weekly meeting) shows up as one single definition. Setting this to `True` expands it so you get a row for *every* occurrence of that meeting.
3.  **Data Normalization:** The script checks for `dateTime` (e.g., "2023-11-25T14:00:00") and `date` (e.g., "2023-11-25"). All-day events only have `date`. The script grabs whichever exists to prevent errors.
