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
