\# Hospital Operations Dashboard



An interactive hospital operations and analytics project built using MySQL and Python. Inspired by nearly eight years of experience working in an emergency department, this project simulates patient flow, hospital capacity, room management, and clinical operations.



\## Project Overview



\- 11 hospital departments

\- 361 patient rooms

\- 1,000 synthetic patients

\- 815 emergency department encounters

\- 168 inpatient admissions

\- Interactive dashboards connected directly to MySQL



\## Dashboard Features



\### Hospital Overview

\- Department occupancy

\- Available and occupied rooms

\- Automated capacity alerts

\- Patient placement queues



\### Emergency Department

\- Current patient census

\- ED waiting room tracking

\- ESI acuity analysis

\- Average patient wait times

\- Admission rates



\### Room Management

\- Interactive department selection

\- Color-coded room statuses

\- Patient room assignments

\- Room availability tracking



\### Inpatient Analytics

\- Admissions and discharges

\- Current inpatient census

\- Average length of stay

\- Department-level analytics



\## Technical Skills Demonstrated



\- Relational database design

\- Primary and foreign keys

\- SQL joins and aggregate functions

\- Window functions

\- SQL views

\- Stored procedures

\- Transactions and error handling

\- Data integrity testing

\- Python programming

\- Interactive data visualization

\- Role-based database access



\## Technologies Used



\- MySQL

\- MySQL Workbench

\- Python 3.13

\- Streamlit

\- Pandas

\- Plotly

\- GitHub



\## Database Architecture



!\[Hospital ER Diagram](1.1%20hospital\_erd.png)



\## Running the Project Locally



1\. Import the SQL database export into MySQL.

2\. Create a read-only database account.

3\. Install Python and the required packages:



&#x20;  ```bash

&#x20;  python -m pip install -r requirements.txt

&#x20;  ```



4\. Create a local `.streamlit/secrets.toml` file:



&#x20;  ```toml

&#x20;  \[mysql]

&#x20;  host = "localhost"

&#x20;  port = 3306

&#x20;  database = "hospital\_operations"

&#x20;  user = "hospital\_dashboard"

&#x20;  password = "YOUR\_PASSWORD"

&#x20;  ```



5\. Launch the dashboard:



&#x20;  ```bash

&#x20;  python -m streamlit run app.py --server.address 127.0.0.1

&#x20;  ```



\## Data Privacy



All patient information is synthetic. This project does not contain actual patient records or protected health information and is intended for educational and portfolio demonstration purposes.



\## Author



Jon Taylor



IT and Cybersecurity student with nearly eight years of emergency department experience, pursuing a career in healthcare IT, clinical applications, and data analytics.
## Dashboard Screenshots

### Hospital Overview

![Hospital Overview](dashboard_overview.png)

### Room Management

![Room Management](dashboard_rooms.png)

### Emergency Department

![Emergency Department](dashboard_ed.png)


