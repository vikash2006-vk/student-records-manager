
import json
from pathlib import Path

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Records Manager",
    page_icon="🎓",
    layout="wide"
)

DATA_FILE = Path(__file__).parent / "data.json"


def load_records():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict) and isinstance(data.get("students"), list):
            return data["students"]

        return []
    except (json.JSONDecodeError, OSError):
        return []


def save_records(records):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


st.title("🎓 Student Records Manager")
st.write("Manage student information in one place.")

records = load_records()

total_students = len(records)
st.metric("Total Student Records", total_students)

tab1, tab2, tab3 = st.tabs(
    ["📋 View Records", "➕ Add Student", "🔍 Search Student"]
)

with tab1:
    st.subheader("All Student Records")

    if records:
        st.dataframe(
            pd.DataFrame(records),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No student records found.")

with tab2:
    st.subheader("Add a Student")

    with st.form("add_student_form"):
        student_id = st.text_input("Student ID")
        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1, max_value=120, value=18)
        course = st.text_input("Course / Department")

        submitted = st.form_submit_button("Add Student")

        if submitted:
            if not student_id.strip() or not name.strip():
                st.error("Please enter both Student ID and Name.")
            elif any(
                str(r.get("student_id", r.get("id", ""))).lower()
                == student_id.strip().lower()
                for r in records
            ):
                st.error("A student with this ID may already exist.")
            else:
                records.append({
                    "student_id": student_id.strip(),
                    "name": name.strip(),
                    "age": int(age),
                    "course": course.strip()
                })
                save_records(records)
                st.success("Student added successfully!")
                st.rerun()

with tab3:
    st.subheader("Search Student Records")

    query = st.text_input("Search by student name or ID")

    if query:
        matches = [
            record for record in records
            if query.lower() in str(record).lower()
        ]

        if matches:
            st.dataframe(
                pd.DataFrame(matches),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.warning("No matching student found.")

st.caption("Student Records Manager | Python + Streamlit")

