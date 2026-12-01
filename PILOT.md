# Deploy and test reminders

Upload app.py, notifications.py, test_tracker.py, PILOT.md and PRIVACY.md from this update to the existing GitHub repository root. Check for newer team edits to app.py and PRIVACY.md before replacing either. The update was prepared against commit eba4395.

In the deployed Streamlit app settings, open Secrets. Keep the existing Supabase entries and add the following. Place the top-level Discord setting above any [section]. Use a webhook for a dedicated pilot channel and an SMTP account that supports implicit TLS and password or app-password login. Keep real values out of GitHub.

```toml
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/REPLACE/REPLACE"

[smtp]
host = "YOUR_SMTP_HOST"
port = 465
username = "YOUR_SMTP_LOGIN"
password = "YOUR_SMTP_APP_PASSWORD"
sender = "YOUR_VERIFIED_SENDER_EMAIL"
```

Each channel can be enabled independently. Save secrets and reopen the app. Sign in with an account whose inbox you control, save a role, and open My applications → Send a reminder. Click Email me this role once and check the inbox and spam folder. Click Post role to team Discord once and check the dedicated channel. Record the time and capture the two delivered messages with addresses and identifiers redacted.

## Volunteer test

Give each willing tester outside the class a separate pilot account. Share the app and privacy notice and ask “May we record your tester alias, completed tasks and feedback for our COMP 150 presentation?” Record results only with permission.

1. Sign in and search for Bank of Montreal. Choose a Chicago listing, or record which other role you used if the live feed has changed.
2. Open details, save the role, select Applied and enter “Follow up Friday.” Save changes.
3. Sign out and back in. Verify the status and next step persisted.
4. If willing, try email with an inbox you control or post the role to the shared test channel. Check actual receipt.
5. What was confusing? What would make this tracker more useful?

Record one row per actual volunteer: alias | date | consent | role | persistence result | notification received/channel | feedback. Keep credentials and private notes out of the submission. Count only actual participants.

## Automated checks

From the repository root run `python -m pip install -r requirements.txt` followed by `python -m unittest -v test_tracker`. The UI test uses the real snapshot with a simulated API outage and simulated storage. Notification tests simulate mail and Discord. Run the volunteer and delivery checks above to verify the hosted services.
