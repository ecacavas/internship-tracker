# Internship Tracker
## Live Application

[Launch Internship Tracker](https://internship-tracker-nrmw996huwvwpdvxrzuzwb.streamlit.app/)

Browse the latest internship opportunities, search and filter listings, and track your applications online.
## Overview

Internship Tracker is a web application developed for our COMP 150 group project at Loyola University Chicago. The application helps students find internships, organize their applications, and keep track of their progress in one place.

The application currently contains 130 internship listings from a November 10, 2026 data snapshot.

## Features

- Browse internship opportunities.
- Search by company or job title.
- Filter internships that provide pay information.
- View internship details and employer links.
- Sign into a personal account.
- Save internships to an application tracker.
- Update application statuses.
- Add notes about next steps.
- Remove saved internships.
- Access previously saved applications after signing back in.

## Technologies Used

- Python
- Streamlit
- Supabase
- SQL
- CSV
- GitHub

## Installation and Local Setup

### 1. Install Python

Python 3.10 or newer is required.

Download Python at https://www.python.org/downloads/.

### 2. Download the project

Clone the GitHub repository or download the project as a ZIP file and extract it.

Open Terminal and navigate to the project folder.

### 3. Install dependencies

Run:

`python3 -m pip install -r requirements.txt`

### 4. Configure Supabase

Obtain the Supabase project URL and public anon key from the project team.

Create a folder called `.streamlit` inside the project directory.

Inside that folder, create a file named `secrets.toml` containing:

```toml
SUPABASE_URL = "YOUR_PROJECT_URL"
SUPABASE_ANON_KEY = "YOUR_ANON_KEY"
```

Do not upload this configuration file or account passwords to GitHub.

Supabase configuration is optional for browsing internships but required for account authentication and saved applications.

### 5. Run the application

Run:

`python3 -m streamlit run app.py`

The application should open in your browser at:

http://localhost:8501

### 6. Sign into an account

Test accounts are created by the project team through Supabase Authentication.

For pilot testing, accounts can be created directly with an email address, password, and automatic email confirmation. This avoids requiring a separate password recovery page.

## Project Structure

| File | Purpose |
|---|---|
| app.py | Main application interface |
| storage.py | Supabase authentication and database communication |
| schema.sql | Database structure and security policies |
| internships.csv | Internship listing data |
| extract.py | Extracts internship data from the notebook |
| requirements.txt | Required Python packages |
| README.md | Project documentation and instructions |

## Application Screenshots

### Browse Internships
![Browse Internships](browse.png)

### Internship Details
![Internship Details](details.png)

### My Applications
![My Applications](applications.png)

## Testing

Local application testing was completed successfully on December 1, 2026.

The following features were tested:

- Application installation and startup
- Loading internship listings
- Supabase authentication
- Saving internships
- Viewing saved applications
- Updating application statuses
- Adding next-step notes
- Saving information between login sessions
- Removing saved applications

Additional outside user testing and feedback will help identify improvements to the application.

## Data Source

The internship listings were obtained through the team's supplied notebook using the Open-Tech-Internships-2027 GitHub repository.

https://github.com/dreamworkhq/Open-Tech-Internships-2027

The current dataset is a historical snapshot. Users should verify internship availability, compensation, and eligibility directly through employer websites.

## Privacy and Security

Internship Tracker uses Supabase Authentication to manage user accounts. Saved internships, application statuses, and next-step notes are stored in Supabase.

Row-level security policies are designed to restrict users to their own application records.

Users can remove saved internships through the application. The project team can administer the database and delete accounts upon request.

Users should avoid entering sensitive personal information into application notes.

For more information, see our [Privacy Notice](PRIVACY.md).

## Future Improvements

- Automatically updated internship listings
- Custom internship API
- RSS feed
- Email notifications
- Discord notifications
- Public application distribution

## Contributors

- Eric Cacavas: Application development, database integration, and deployment.
- Vincent Jiang: Internship data service and API development.
- Eric Meth: Documentation, application testing, user feedback, and notifications.

## AI Disclosure

AI tools, including ChatGPT and Codex, were used to assist with application development, debugging, documentation, and installation instructions. The project team is responsible for reviewing and testing the final application.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.
