# pages/Survey.py
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date

st.set_page_config(page_title="Survey", page_icon="📝", layout="centered")

DATA_CSV = Path(__file__).resolve().parents[1] / "data.csv"

st.title("📝 Study Survey")
st.write("Log a study session. Entries append to **data.csv**.")

# Session buffer so Visuals updates instantly (no refresh)
if "new_rows" not in st.session_state:
    st.session_state["new_rows"] = []

with st.form("study_form"):
    col1, col2 = st.columns(2)
    with col1:
        session_date = st.date_input("Date", value=date.today())
        course = st.selectbox(
            "Course",
            ["CS 1301","MATH 1113","ENGL 1101","HIST 2112","HTS 2018","Other"]
        )
    with col2:
        hours = st.number_input("Hours studied", min_value=0.0, max_value=16.0, step=0.5, value=1.5)
        mood = st.slider("Mood after studying (1=😫, 5=😄)", 1, 5, 3)
    notes = st.text_input("Notes (optional)", max_chars=80, placeholder="e.g., finished HW, reviewed loops")

    submitted = st.form_submit_button("Add to CSV")

if submitted:
    row = {
        "date": pd.to_datetime(session_date).date().isoformat(),
        "course": course,
        "hours": float(hours),
        "mood": int(mood),
        "notes": notes.strip()
    }
    write_header = not DATA_CSV.exists()
    pd.DataFrame([row]).to_csv(DATA_CSV, mode="a", index=False, header=write_header)

    st.session_state["new_rows"].append(row)

    st.success("Added! Your entry is saved to data.csv and live in Visuals.")
    st.dataframe(pd.DataFrame([row]), use_container_width=True)

st.divider()
st.caption("Columns: date, course, hours, mood (1–5), notes")
