import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Hospital Operations Dashboard",
    layout="wide"
)

def query(sql):
    connection = mysql.connector.connect(
        **dict(st.secrets["mysql"])
    )
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(sql)
        return pd.DataFrame(cursor.fetchall())
    finally:
        cursor.close()
        connection.close()

st.title("Hospital Operations Dashboard")
st.caption("Healthcare IT portfolio project | Synthetic data")

st.sidebar.button("Refresh Data")

overview, emergency, rooms, inpatient = st.tabs([
    "Hospital Overview",
    "Emergency Department",
    "Room Management",
    "Inpatient Analytics"
])

with overview:
    capacity = query("SELECT * FROM vw_capacity_alerts")

    st.header("Hospital Capacity")

    c1, c2, c3 = st.columns(3)

    c1.metric("Occupied Rooms", capacity["occupied_rooms"].sum())
    c2.metric("Available Rooms", capacity["available_rooms"].sum())
    c3.metric("Patients Waiting", capacity["pending_patients"].sum())

    capacity["occupancy_pct"] = pd.to_numeric(
        capacity["occupancy_pct"]
    )

    fig = px.bar(
        capacity,
        x="department_name",
        y="occupancy_pct",
        color="capacity_alert",
        color_discrete_map={
            "Critical": "#DC2626",
            "Full": "#DC2626",
            "High": "#F59E0B",
            "Normal": "#16A34A"
        },
        labels={
            "department_name": "Department",
            "occupancy_pct": "Occupancy (%)",
            "capacity_alert": "Capacity Alert"
        }
    )

    st.plotly_chart(fig)
    st.dataframe(capacity, hide_index=True)

with emergency:
    census = query(
        "SELECT * FROM vw_ed_current_census"
    ).iloc[0]

    st.header("Emergency Department")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Current Patients", census["current_ed_patients"])
    c2.metric("Occupied Rooms", census["occupied_rooms"])
    c3.metric("Waiting Room", census["patients_waiting"])
    c4.metric("Occupancy", f'{census["occupancy_pct"]}%')

    st.subheader("ED Waiting Room")

    waiting = query("""
        SELECT * FROM vw_ed_waiting_room
        ORDER BY esi_level, arrival_datetime
    """)

    st.dataframe(waiting, hide_index=True)
with rooms:
    st.header("Hospital Room Management")

    room_data = query("SELECT * FROM vw_room_occupancy")

    department = st.selectbox(
        "Select Department",
        sorted(room_data["department_name"].unique())
    )

    selected_rooms = room_data[
        room_data["department_name"] == department
    ].sort_values("room_number")

    colors = {
        "Occupied": "red",
        "Available": "green",
        "Awaiting Cleaning": "orange",
        "Cleaning in Progress": "blue",
        "Out of Service": "gray"
    }

    columns = st.columns(5)

    for i, (_, room) in enumerate(selected_rooms.iterrows()):
        with columns[i % 5]:
            with st.container(border=True):
                st.markdown(f'**{room["room_number"]}**')
                status = room["room_status"]
                color = colors.get(status, "gray")
                st.markdown(f":{color}[{status}]")

                if pd.notna(room["encounter_id"]):
                    st.caption(
                        f'Encounter: {int(room["encounter_id"])}'
                    )
with emergency:

    st.subheader("ED Performance Metrics")

    metrics = query(
        "SELECT * FROM vw_ed_executive_summary"
    ).iloc[0]

    c1, c2, c3 = st.columns(3)

    c1.metric("Total ED Visits",
              metrics["total_ed_visits"])

    c2.metric("Admission Rate",
              f'{metrics["admission_rate_pct"]}%')

    c3.metric("Average Wait",
              f'{metrics["avg_wait_minutes"]} min')

    acuity = query("""
        SELECT esi_level,
               ROUND(AVG(triage_to_provider_minutes), 1)
                   AS avg_wait_minutes
        FROM vw_ed_workflow_metrics
        WHERE triage_to_provider_minutes IS NOT NULL
            AND esi_level IS NOT NULL
        GROUP BY esi_level
        ORDER BY esi_level
    """)

    acuity["avg_wait_minutes"] = pd.to_numeric(
        acuity["avg_wait_minutes"]
    )

    fig = px.bar(
        acuity,
        x="esi_level",
        y="avg_wait_minutes",
        title="Average ED Wait Time by Acuity",
        color="esi_level",
        labels={
            "esi_level": "ESI Level",
            "avg_wait_minutes": "Average Wait (Minutes)"
        }
    )

    st.plotly_chart(fig)
with inpatient:
    st.header("Inpatient Analytics")

    summary = query(
        "SELECT * FROM vw_inpatient_executive_summary"
    ).iloc[0]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Admissions",
              summary["total_admissions"])

    c2.metric("Current Patients",
              summary["current_patients"])

    c3.metric("Discharges",
              summary["total_discharges"])

    c4.metric(
        "Average Length of Stay",
        f'{summary["avg_length_of_stay_days"]} days'
    )

    admissions = query("""
        SELECT department_name,
               SUM(admission_status = 'Currently Admitted')
                   AS current_patients,
               SUM(admission_status = 'Discharged')
                   AS discharged_patients
        FROM vw_inpatient_metrics
        GROUP BY department_name
    """)

    admissions["current_patients"] = pd.to_numeric(
        admissions["current_patients"]
    )

    admissions["discharged_patients"] = pd.to_numeric(
        admissions["discharged_patients"]
    )

    fig = px.bar(
        admissions,
        x="department_name",
        y=["current_patients", "discharged_patients"],
        title="Inpatient Census by Department",
        barmode="group"
    )

    st.plotly_chart(fig)
    st.dataframe(admissions, hide_index=True)