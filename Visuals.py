# pages/Visuals.py
import streamlit as st
import pandas as pd
import plotly.express as px
import json
from pathlib import Path

st.set_page_config(page_title="Visuals", page_icon="📈", layout="wide")

ROOT = Path(__file__).resolve().parents[1]
DATA_CSV = ROOT / "data.csv"
DATA_JSON = ROOT / "data.json"

st.title("📈 Visuals — Study Time + Focus")

# ---- Load CSV + session rows ----
if DATA_CSV.exists():
    df = pd.read_csv(DATA_CSV)
else:
    df = pd.DataFrame(columns=["date","course","hours","mood","notes"])

if not df.empty:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["hours"] = pd.to_numeric(df["hours"], errors="coerce")
    df["mood"]  = pd.to_numeric(df["mood"], errors="coerce")

new_rows = st.session_state.get("new_rows", [])
if new_rows:
    df_new = pd.DataFrame(new_rows)
    df_new["date"] = pd.to_datetime(df_new["date"], errors="coerce")
    df_new["hours"] = pd.to_numeric(df_new["hours"], errors="coerce")
    df_new["mood"]  = pd.to_numeric(df_new["mood"], errors="coerce")
    df = pd.concat([df, df_new], ignore_index=True)

# ---- Sidebar filters (two interactions) ----
st.sidebar.header("Filters")
courses = sorted(df["course"].dropna().unique()) if not df.empty else []
sel_courses = st.sidebar.multiselect("Courses", options=courses, default=courses)
min_h = float(df["hours"].min()) if not df.empty else 0.0
max_h = float(df["hours"].max()) if not df.empty else 6.0
hour_range = st.sidebar.slider("Hours range", 0.0, max(6.0, max_h), (0.0, max(4.0, min(6.0, max_h))), step=0.5)

if not df.empty:
    mask = df["hours"].between(hour_range[0], hour_range[1])
    if sel_courses:
        mask &= df["course"].isin(sel_courses)
    df_f = df[mask].copy()
else:
    df_f = df.copy()

st.write("Two **dynamic** charts from CSV and one **static** chart from JSON.")

# ---- 1) Dynamic: Total Hours by Course ----
st.subheader("1) Total Hours by Course (Dynamic, CSV)")
if df_f.empty:
    st.warning("No data yet. Add entries on the Survey page.")
else:
    by_course = df_f.groupby("course", as_index=False)["hours"].sum()
    fig1 = px.bar(by_course, x="course", y="hours", title=None)
    st.plotly_chart(fig1, use_container_width=True)

# ---- 2) Dynamic: Average Mood Over Time ----
st.subheader("2) Average Mood Over Time (Dynamic, CSV)")
if df_f.empty:
    st.warning("No data yet. Add entries on the Survey page.")
else:
    by_date = df_f.groupby("date", as_index=False)["mood"].mean().sort_values("date")
    fig2 = px.line(by_date, x="date", y="mood", markers=True, title=None)
    st.plotly_chart(fig2, use_container_width=True)

# ---- 3) Static: Weekly Focus from JSON ----
st.subheader("3) Weekly Focus Split (Static, JSON)")
if DATA_JSON.exists():
    with open(DATA_JSON, "r", encoding="utf-8") as f:
        jdata = json.load(f)
else:
    jdata = {"weekly_focus": []}

df_focus = pd.DataFrame(jdata.get("weekly_focus", []))  # area, minutes
if df_focus.empty:
    st.info("Edit **data.json** to add `weekly_focus` with {area, minutes}. See template file.")
else:
    fig3 = px.pie(df_focus, names="area", values="minutes", title=None)
    st.plotly_chart(fig3, use_container_width=True)

st.divider()
st.caption("Dynamic charts use CSV; static chart uses JSON. Session State carries new rows from Survey.")
