
# Internship Tracker: Testing and User Feedback

## Testing Overview

Testing was conducted on December 1, 2026, to evaluate the functionality, reliability, usability, and usefulness of Internship Tracker.

Testing included internal application testing and outside user testing through a Google Forms survey.

## Internal Application Testing

The project team tested the application locally and through its public cloud deployment.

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
| Public API accessibility | Passed |
| API integration with Streamlit | Passed |
| Public RSS feed | Passed |
| Manual GitHub Actions workflow execution | Passed |
| Automatic Render redeployment | Passed |
| Email notification delivery | Passed |
| Discord notification delivery | Passed |
| Slack notification delivery | Passed |
| Scheduled daily workflow execution | Pending verification |

## Outside User Testing

Outside user testing was conducted using Google Forms. Participants were provided with a link to the public application and asked to explore its features before completing a feedback survey.

A total of 14 participants submitted responses on December 1, 2026.

The survey evaluated ease of navigation, application functionality, usefulness, technical issues, favorite features, recommended improvements, and future interest in using the application.

## Quantitative Results

| Metric | Result |
|---|---|
| Total participants | 14 |
| Average ease of navigation | 4.36 out of 5 |
| Average application usefulness | 4.57 out of 5 |
| Participants reporting all tested features worked | 13 out of 14 (92.9%) |
| Participants reporting most features worked | 1 out of 14 (7.1%) |
| Participants who would use the application again | 11 out of 14 (78.6%) |
| Participants who might use the application again | 3 out of 14 (21.4%) |
| Participants who would not use the application again | 0 out of 14 (0%) |

## Features Tested by Outside Users

Participants were able to select multiple features that they tested.

| Feature | Participants | Percentage |
|---|---|---|
| Browsing internships | 14 | 100% |
| Searching for internships | 11 | 78.6% |
| Filtering by pay information | 11 | 78.6% |
| Viewing internship details | 9 | 64.3% |
| Opening employer links | 7 | 50.0% |
| Saving internships | 4 | 28.6% |
| Updating application statuses | 3 | 21.4% |
| Adding notes and next steps | 2 | 14.3% |
| Removing saved internships | 2 | 14.3% |

## Positive User Feedback

Participants identified several strengths of the application:

- Simple and easy-to-use interface.
- Ability to filter internships by pay information.
- Large selection of available internships.
- Convenient search functionality.
- Ability to save internship opportunities.
- Direct links to employer websites.
- Access to internship information in one place.

Several participants specifically identified pay filtering as their favorite feature.

## Reported Issues

One participant reported difficulty returning to the wider internship search after opening an individual internship listing.

The remaining 13 participants reported that all the features they tested worked properly.

The navigation issue should be investigated in future development.

Outside user testing focused primarily on browsing, searching, and filtering. Fewer participants tested the account and application tracking features, so additional testing of those features would be beneficial.

## Recommended Improvements

Based on participant feedback, the following improvements were identified:

### Navigation and User Interface

- Improve navigation between internship details and search results.
- Reduce visual clutter.
- Add more color differentiation.
- Make the application more visually interesting.

### Internship Information

- Provide more detailed internship descriptions.
- Include job responsibilities and employer requirements when available.
- Display more information before users visit employer websites.

### Search and Filtering

- Add location filters for cities, states, and regions.
- Add filters for specific industries and career fields.
- Expand filtering options for unpaid internships.
- Increase the variety of internship opportunities.

### Additional Features

- Allow users to enter resume information.
- Provide personalized internship recommendations based on user qualifications and interests.

## Testing Limitations

The outside user testing sample consisted of 14 participants and may not represent all potential users.

Participants tested different combinations of features, and not every participant tested account authentication or application tracking.

The survey results are based on participant feedback rather than independently monitored testing sessions.

Additional testing would help evaluate the application across more devices, browsers, and user scenarios.

## Testing Conclusion

Overall, the testing results were very positive. Internship Tracker received an average navigation rating of 4.36 out of 5 and an average usefulness rating of 4.57 out of 5.

Thirteen of the fourteen participants reported that all the features they tested worked properly. Eleven participants stated that they would use the application in the future, while the remaining three stated that they might use it.

The results suggest that Internship Tracker is a useful and accessible tool for students searching for internships. The feedback also helped identify areas for improvement, particularly navigation, internship descriptions, filtering options, and visual design.

The project team will use this feedback to guide future improvements to the application.

## Privacy

Participant names and individual identifying information have been excluded from this public report.

Only aggregated survey results and anonymized feedback are included.

## Testing Information

- Testing date: December 1, 2026
- Outside survey responses: 14
- Survey platform: Google Forms
- Course: COMP 150
- Institution: Loyola University Chicago
- Project: Internship Tracker

[Launch Internship Tracker](https://internship-tracker-nrmw996huwvwpdvxrzuzwb.streamlit.app/)
