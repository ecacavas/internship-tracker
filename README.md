# Internship Tracker — hosted edition

Python and Streamlit app for browsing the 130 listings in the November 10, 2026 snapshot and saving applications in Supabase. 
A Python and Streamlit application that helps students discover internship opportunities and organize their applications in one place.

Internship Tracker provides a searchable collection of internship listings and allows users to save opportunities, track application progress, and record their next steps.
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
# Internship Tracker

A Python and Streamlit application that helps students discover internship opportunities and organize their applications in one place.

Internship Tracker provides a searchable collection of internship listings and allows users to save opportunities, track application progress, and record their next steps.

## Features

- **Browse internships:** Explore a collection of 130 internship listings from the November 10, 2026 data snapshot.
- **Search opportunities:** Search listings by company or job role.
- **Filter listings:** Narrow opportunities using the pay filter.
- **View listing details:** Review internship information and follow links to employer websites.
- **Save applications:** Keep track of internships you are interested in.
- **Track application progress:** Organize saved opportunities using the following statuses:
  - Interested
  - Applied
  - Interviewing
  - Closed
- **Record next steps:** Add notes about what you need to do next for each application.
- **Secure user accounts:** Use Supabase Authentication to sign in and access your own saved application records.

## Technology

| Technology | Purpose |
|---|---|
| Python | Application programming language |
| Streamlit | User interface |
| Supabase | Authentication and database storage |
| SQL | Database schema and row-level security |
| CSV | Internship listing data |

## Project Structure

```text
internship-tracker/
├── app.py
├── storage.py
├── schema.sql
├── internships.csv
├── extract.py
├── requirements.txt
├── README.md
├── .streamlit/
│   └── secrets.toml.example
└── Data_in_Hand_COMP_150.ipynb
```

## Getting Started

### Requirements

- Python 3.10 or newer
- Git
- A Supabase account
- A local copy of this repository

### 1. Clone the repository

```bash
git clone https://github.com/ecacavas/internship-tracker.git
cd internship-tracker
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure Supabase

1. Create a project in the [Supabase Dashboard](https://supabase.com/dashboard).
2. Open the SQL Editor and run the contents of `schema.sql`.
3. Locate your project's URL and publishable/anonymous key in the Supabase project settings.
4. Create your own authentication account through Supabase.
5. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
6. Add your own Supabase project URL and publishable/anonymous key to the secrets file.

**Important:** Never commit passwords, private credentials, or Supabase service-role keys to GitHub.

### 4. Run the application

```bash
python -m streamlit run app.py
```

Streamlit will provide a local URL where you can open the application in your browser.

## Database and Security

The application uses Supabase Authentication for user sign-in and a Supabase database for saved internship applications.

The database schema uses Row Level Security (RLS) policies to restrict users to their own application records.

Saved information includes:

- Internship listing IDs
- Application statuses
- Next-step notes

The application does not use the Streamlit filesystem or GitHub repository to store users' saved application data.

## Internship Data

The current application uses a historical snapshot containing 130 internship listings dated November 10, 2026.

The dataset was obtained from the team's supplied internship research notebook and the [Open-Tech-Internships project](https://github.com/dreamworkhq/Open-Tech-Internships-2027).

This is not currently a live listing feed. Internship availability, deadlines, eligibility requirements, and compensation should always be verified on the employer's official website.

Missing compensation information should be treated as unknown, not as unpaid.

## Screenshots

Screenshots of the application will be added here to demonstrate its main features.

Suggested screenshots:

- Main internship browsing page
- Search and filtering
- Internship details
- Saved applications and status tracking

*Screenshots will be added after the final application is tested.*

## Privacy

The application uses Supabase Authentication to manage user accounts. Saved internship records, application statuses, and next-step notes are stored in the project's Supabase database.

Users can remove saved application records through the application. The project team can administer the database and handle account deletion requests.

Please do not include passwords or sensitive personal information in application notes.

Before outside testing begins, the team will provide its contact information and obtain permission from testers. Technical logs may also be processed by the hosting and database providers under their respective privacy policies.

For questions about the project's data handling, contact:

**Project contact:** [Add team contact email]

## Current Development Status

The current hosted edition provides internship browsing and application tracking using Streamlit and Supabase.

The following proposed features require separate development and verification before they can be described as available:

- Custom internship API
- Scheduled internship data updates
- RSS feed for new opportunities
- Email notifications
- Discord notifications
- Microsoft Store packaging

This README will be updated as these features are completed and tested.

## Contributors

This project was developed as part of a COMP 150 group final project.

- Eric Cacavas
- Vincent Jiang
- Eric Meth

## AI Disclosure

AI assistance was used to help generate portions of the hosted-edition source code, database schema, and setup documentation. The project team is responsible for reviewing, testing, understanding, and verifying the final implementation.

## License

[Add the license selected by the project team.]
