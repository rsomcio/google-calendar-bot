### Create the "Bot" with Service Account

1.  Go to the **[Google Cloud Console](https://console.cloud.google.com/iam-admin/serviceaccounts)**.
2.  Select your project.
3.  Click **+ CREATE SERVICE ACCOUNT**.
      * **Name:** `calendar-bot` (or similar).
      * **Description:** "Reads calendar data for web app."
4.  Click **Create and Continue**. You can skip the "Grant this service account access to project" step (it's not needed for this).
5.  Once created, click on the new service account in the list to open its details.
6.  **Copy the Email Address:** It will look like `calendar-bot@project-name.iam.gserviceaccount.com`. **Save this for Step 2.**
7.  Go to the **Keys** tab \> **Add Key** \> **Create new key** \> **JSON**.
8.  This will download a file. Rename it to `service_account.json` and put it in your project folder.

### Share Your Calendar

A Service Account is technically a separate Google user. It cannot see your calendar unless you explicitly invite it.

1.  Open **[Google Calendar](https://calendar.google.com/)** in your browser.
2.  On the left sidebar, find the calendar you want to scrape.
3.  Click the three dots **(:)** \> **Settings and sharing**.
4.  Scroll down to **Share with specific people or groups**.
5.  Click **Add people and groups**.
6.  Paste the **Service Account Email** you copied in Step 1.
7.  Set permissions to **"See all event details"**.
8.  **Note the Calendar ID:** Scroll down to the "Integrate calendar" section on that same page. Copy the **Calendar ID** (it usually looks like your email address, e.g., `john.doe@gmail.com` or a long string for secondary calendars).

### calendar_service.py


**Install dependencies:**

```bash
pip install google-auth google-api-python-client pandas
```
