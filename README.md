# Internship Tracker — hosted edition

Python and Streamlit app for browsing the 130 listings in the November 10, 2026 snapshot and saving applications in Supabase. Includes company/role search, pay filter, listing details, statuses, next steps, and removal.

## Deploy

1. Create a Supabase project at https://supabase.com/dashboard. In SQL Editor, run schema.sql. It creates the application table and row-level security so signed-in users can access only their own application records.
2. In Supabase Authentication > Users, create a pilot account for yourself. Create separate accounts for testers, with their permission. Use the dashboard's confirmed-user option where offered. Choose passwords privately and give each tester their own credentials.
3. Find the project URL and publishable/anon key in your project's API/connect settings. Never use a service-role or secret key in this app.
4. Create a GitHub repository and upload this folder's contents, including internships.csv, app.py, storage.py, and requirements.txt. Do not upload secrets.toml or passwords.
5. Sign in at https://share.streamlit.io and choose Create app. Select the repository, branch, and app.py as the entry point.
6. In the app's Advanced settings / Secrets, enter the two lines shown in .streamlit/secrets.toml.example with your actual URL and publishable/anon key. Deploy.
7. Open the public URL, search for Bank of Montreal, open the Chicago wealth management role, sign in, and save it. Open My applications, select Applied, enter a next step, and click Save changes.
8. Reload, sign back in, and confirm that the saved record remains. Sign in as a second pilot user and confirm that the first user's records are absent.

Supabase setup and the actual hosted deployment must be verified with your own accounts. The project includes no real credentials. Browsing works before Supabase is configured, and saving explains that configuration is needed. Auth tokens expire; sign out and back in if a session expires.

## Run locally

Python 3.10 or newer:

    python -m pip install -r requirements.txt

Copy .streamlit/secrets.toml.example to .streamlit/secrets.toml and supply your Supabase settings, then:

    python -m streamlit run app.py

The CSV is ready to use. Regenerate it with python extract.py.

## Architecture and presentation

extract.py reads the notebook and exports the CSV. app.py displays the three views. storage.py makes HTTPS requests to Supabase Auth for sign-in and to its REST API for application storage. schema.sql enforces ownership on the server even if someone tampers with a request. No user application data is stored in GitHub or on the Streamlit filesystem.

This edition uses Supabase's existing REST API. It does not yet implement the custom API, scheduled live data, notifications, RSS, or Store package proposed for extra credit. It is the Python hosting foundation. Microsoft Store PWA compatibility and packaging still require separate work.

## Data and privacy

Listings come from https://github.com/dreamworkhq/Open-Tech-Internships-2027/blob/main/BUSINESS.md via the team's supplied notebook. This is a historical snapshot, not a live listing feed. Missing pay is unknown. Dates, eligibility, and pay periods must be checked on employer pages.

Pilot privacy notice: accounts use email and credentials handled by Supabase Auth. Saved listing IDs, application statuses, and next steps are stored in the project's Supabase database. Users can remove saved records in the app. The project team can administer the database and delete accounts on request. Streamlit and Supabase process technical logs under their own terms. Avoid sensitive information in notes. Before recruiting outside users, provide the team's actual contact details and obtain permission for testing and feedback.

## AI disclosure

Codex helped generate this hosted-edition source, schema, and setup instructions. The team should verify the deployed system and understand the code before presenting.
