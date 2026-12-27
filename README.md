# Hospital Operations Dashboard

An interactive healthcare operations and analytics project inspired by nearly eight years of emergency department experience. Built with MySQL and Python using entirely synthetic patient data.

![Hospital Overview](dashboard_overview.png)

## Project Overview

- 11 hospital departments
- 361 patient rooms
- 1,000 synthetic patients
- 815 emergency department encounters
- 168 inpatient admissions

## Features

- Hospital capacity and occupancy monitoring
- Automated department capacity alerts
- Emergency department census and waiting room
- ESI acuity and wait-time analytics
- Interactive room management
- Inpatient admission and discharge analytics in SQL
- Patient placement, transfer and room cleaning workflows

## Room Management

![Room Management](dashboard_rooms.png)

### Inpatient Analytics

![Inpatient Analytics Dashboard](dashboard_inpatient.png)

## Emergency Department Analytics

![Emergency Department](dashboard_ed.png)

## Database Architecture

![Hospital ER Diagram](1.1%20hospital_erd.png)

## Technologies Used

- MySQL and MySQL Workbench
- Python 3.13
- Streamlit
- Pandas
- Plotly
- GitHub

## Technical Skills Demonstrated

- Relational database design
- Primary and foreign keys
- SQL joins, views and window functions
- Stored procedures and transactions
- Database integrity testing
- Read-only database access
- Interactive data visualization

## Running Locally

1. Create the hospital_operations database in MySQL.
2. Import the included Jons 1.1.sql database export.
3. Create a read-only database account with SELECT access.
4. Install Python and run:

       python -m pip install -r requirements.txt

5. Create a local .streamlit/secrets.toml file:

       [mysql]
       host = "localhost"
       port = 3306
       database = "hospital_operations"
       user = "hospital_dashboard"
       password = "YOUR_PASSWORD"

6. Launch the dashboard:

       python -m streamlit run app.py --server.address 127.0.0.1

## Data Privacy

All patient information is synthetic. No actual patient records or protected health information are included. This project is intended for educational and portfolio demonstration purposes.

## Author

Jon Taylor

IT and Cybersecurity student pursuing a career in healthcare IT, clinical applications, and data analytics.
