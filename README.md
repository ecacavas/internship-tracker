
# Internship Tracker

## Live Application

[Launch Internship Tracker](https://internship-tracker-nrmw996huwvwpdvxrzuzwb.streamlit.app/)

Browse the latest internship opportunities, search and filter listings, and track your applications online.

## Overview

Internship Tracker is a web application developed for our COMP 150 group project at Loyola University Chicago. The application helps students find internships, organize their applications, and keep track of their progress in one place.

As of December 1, 2026, the application contains 487 unique internship listings, an increase from the original 130 listings.

The application uses a custom API and an automated data collection system configured to update internship listings daily. The application, API, database, and automated workflows are hosted in the cloud and do not require a local computer to remain running.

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
- Retrieve internship listings through a custom API.
- Automatically collect updated internship data daily.
- Automatically redeploy the API after the data update workflow.
- Access internship listings through a public RSS feed.
- Access the application from a web browser without installing software.
- Receive internship notifications through email.
- Receive internship notifications through Discord.
- Receive internship notifications through Slack.

## Technologies Used

- Python
- Streamlit
- Streamlit Community Cloud
- Supabase
- SQL
- CSV
- FastAPI
- Render
- GitHub
- GitHub Actions
- REST API
- RSS and XML
- Email notifications
- Discord
- Slack

## Custom Internship API

The project includes a publicly hosted REST API developed using FastAPI and deployed through Render.

[Access the Interactive Internship API](https://internship-tracker-api-apbe.onrender.com/docs)

The Streamlit application connects to this API to retrieve updated internship listings.

### API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | API homepage |
| `/internships` | Returns internship listings |
| `/internships/search?q=keyword` | Searches internship listings |
| `/stats` | Returns internship dataset statistics |
| `/rss` | Returns internship listings as an RSS feed |
| `/docs` | Interactive API documentation |

### Direct Links

- [All Internship Listings](https://internship-tracker-api-apbe.onrender.com/internships)
- [Internship Statistics](https://internship-tracker-api-apbe.onrender.com/stats)
- [API Documentation](https://internship-tracker-api-apbe.onrender.com/docs)
- [RSS Feed](https://internship-tracker-api-apbe.onrender.com/rss)

The API is publicly accessible and does not require an account to retrieve internship listings.

## Automatic Data Updates

The project uses GitHub Actions to automate internship data collection.

The workflow is scheduled to run daily at 14:00 UTC, which is 8:00 AM Central Standard Time or 9:00 AM Central Daylight Time.

The automated process follows these steps:

1. GitHub Actions starts the scheduled workflow.
2. The Python data collection script retrieves internship listings from the source repository.
3. Internship information is extracted and organized.
4. Duplicate internship listings are removed.
5. The updated dataset is saved as a CSV file.
6. Dataset changes are committed to the GitHub repository.
7. A secure deployment hook requests a new Render deployment.
8. The Streamlit application retrieves internship listings from the hosted API.

The workflow can also be triggered manually through the GitHub Actions dashboard.

Manual workflow execution and automatic Render redeployment were successfully tested on December 1, 2026. Verification of the first scheduled daily run is pending.


## Notification System

Internship Tracker includes a notification system that allows users to stay informed about internship opportunities without constantly checking the application.

The notification system supports three communication platforms:

| Platform | Purpose | Status |
|---|---|---|
| Email | Delivers internship alerts through email | Working |
| Discord | Delivers internship alerts to a Discord channel | Working |
| Slack | Delivers internship alerts to a Slack channel | Working |

All three notification methods were successfully implemented and tested on December 1, 2026.

The notification system makes internship opportunities more accessible by allowing users to receive updates through multiple communication platforms.


### Notification Screenshots

The following screenshots demonstrate successful notification delivery across all three supported platforms.

#### Email Notifications

<p align="center">
  <img src="email-notifications-1.png" width="48%">
  <img src="email-notifications-2.png" width="48%">
</p>

#### Discord Notifications

<p align="center">
  <img src="discord-notifications-1.png" width="48%">
  <img src="discord-notifications-2.png" width="48%">
</p>

#### Slack Notifications

<p align="center">
  <img src="slack-notifications-1.png" width="48%">
  <img src="slack-notifications-2.png" width="48%">
</p>


## System Architecture

| Component | Platform | Purpose |
|---|---|---|
| Web application | Streamlit Community Cloud | User interface |
| Internship API | Render | Provides internship data |
| Authentication | Supabase | Manages user accounts |
| Database | Supabase | Stores saved applications, statuses, and notes |
| Data collection | Python | Retrieves and processes internship listings |
| Automation | GitHub Actions | Runs daily updates and requests API redeployment |
| Source code | GitHub | Stores project files and version history |
| RSS feed | FastAPI and Render | Provides internship listings through RSS |

All major application components are hosted in the cloud.

## Installation and Local Setup

The public application does not require installation. The following instructions are intended for developers who want to run the application locally.

### 1. Install Python

Python 3.10 or newer is required.

Download Python at https://www.python.org/downloads/.

### 2. Download the Project

Clone the GitHub repository:

```bash
git clone https://github.com/ecacavas/internship-tracker.git
cd internship-tracker
```

Alternatively, download the project as a ZIP file and extract it.

### 3. Install Dependencies

Run:

```bash
python3 -m pip install -r requirements.txt
```

### 4. Configure Supabase

Obtain the Supabase project URL and public anon key from the project team.

Create a folder called `.streamlit` inside the project directory.

Inside that folder, create a file named `secrets.toml` containing:

```toml
SUPABASE_URL = "YOUR_PROJECT_URL"
SUPABASE_ANON_KEY = "YOUR_ANON_KEY"
```

Do not upload this configuration file, private deployment hooks, or account passwords to GitHub.

Supabase configuration is optional for browsing internships but required for account authentication and saved applications.

### 5. Run the Application

Run:

```bash
python3 -m streamlit run app.py
```

The application should open in your browser at:

http://localhost:8501

### 6. Sign Into an Account

Test accounts are created by the project team through Supabase Authentication.

For pilot testing, accounts can be created directly with an email address, password, and automatic email confirmation.

## Project Structure

| File | Purpose |
|---|---|
| `app.py` | Main application interface and API integration |
| `storage.py` | Supabase authentication and database communication |
| `schema.sql` | Database structure and security policies |
| `internships.csv` | Original internship listing dataset |
| `extract.py` | Extracts internship data from the notebook |
| `requirements.txt` | Required application dependencies |
| `data-service/update_data.py` | Automated internship data collection script |
| `data-service/api.py` | Custom FastAPI internship API and RSS feed |
| `data-service/updated_internships.csv` | Updated internship listing dataset |
| `.github/workflows/update.yml` | Automated data update and deployment workflow |
| `README.md` | Project documentation and instructions |
| `PRIVACY.md` | Application privacy notice |
| `LICENSE` | Project license |

## Application Screenshots

### Browse Internships

![Browse Internships](browse.png)

### Internship Details

![Internship Details](details.png)

### My Applications

![My Applications](applications.png)

## Testing

Local and public application testing was completed successfully on December 1, 2026.

The following features were tested:

| Test | Result |
|---|---|
| Application installation and startup | Passed |
| Loading internship listings | Passed |
| Supabase authentication | Passed |
| Saving internships | Passed |
| Viewing saved applications | Passed |
| Updating application statuses | Passed |
| Adding next-step notes | Passed |
| Saving information between login sessions | Passed |
| Removing saved applications | Passed |
| Automated internship data collection | Passed |
| Duplicate removal during data collection | Passed |
| Public API accessibility | Passed |
| API integration with Streamlit | Passed |
| Public RSS feed | Passed |
| Manual GitHub Actions workflow execution | Passed |
| Automatic Render redeployment | Passed |
| Email notification delivery | Passed |
| Discord notification delivery | Passed |
| Slack notification delivery | Passed |
| Scheduled daily workflow execution | Pending verification |
| Additional outside user testing | Completed (14 participants) |

Outside user testing was completed on December 1, 2026, with 14 participants through Google Forms.

- Average ease of navigation: 4.36/5
- Average application usefulness: 4.57/5
- 92.9% reported that all tested features worked properly.
- 78.6% would use the application in the future.

For detailed testing results, participant feedback, and recommended improvements, see our [Testing Report](TESTING.md).

## Data Source

The original internship listings were obtained through the team's supplied notebook using the Open-Tech-Internships-2027 GitHub repository.

https://github.com/dreamworkhq/Open-Tech-Internships-2027

The automated data collection system retrieves internship listings from the repository's BUSINESS.md file.

The original dataset contained 130 internship listings. The updated dataset contained 487 unique internship listings as of December 1, 2026.

Internship information is collected from a third-party source. Users should verify internship availability, compensation, and eligibility directly through employer websites.

## Privacy and Security

Internship Tracker uses Supabase Authentication to manage user accounts. Saved internships, application statuses, and next-step notes are stored in Supabase.

Row-level security policies are designed to restrict users to their own application records.

Users can remove saved internships through the application. The project team can administer the database and delete accounts upon request.

Private deployment credentials are stored using GitHub Actions secrets rather than being included in the public source code.

Users should avoid entering sensitive personal information into application notes.

For more information, see our [Privacy Notice](PRIVACY.md).

## Known Limitations

- Internship availability depends on the accuracy of the original data source.
- Free cloud hosting services may experience startup delays or temporary interruptions.
- Scheduled GitHub Actions workflows may experience delays.
- Internship listings may be removed from the source dataset.

## Future Improvements

- Additional search and filtering options.
- Improved internship data archiving.
- Additional user feedback and usability improvements.
- Expanded internship data sources.
- Additional public application distribution options.

## Contributors

- Eric Cacavas: Application development, database integration, deployment and notification integration. 
- Vincent Jiang: Internship data service API development and API integration. 
- Eric Meth: Documentation, application testing, user feedback, data service development, automated data updates.

## AI Disclosure

AI tools, including ChatGPT and Codex, were used to assist with application development, debugging, API development, automation, documentation, and installation instructions. The project team is responsible for reviewing and testing the final application.

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

Third-party internship data remains subject to its original source's applicable licensing terms.
