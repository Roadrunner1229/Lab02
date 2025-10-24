# HomePage.py
import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Study Sessions Dashboard", page_icon="📚", layout="wide")

st.title("📚 Study Sessions Dashboard")
st.markdown("**CS 1301 | Lab 02**")
st.subheader("👋 Welcome!")

st.write("""
Hi, I'm **Nishan  Watson**.

This app was built as part of my **CS 1301 Lab 02** using Streamlit.

Explore the different sections of this app to:
- ✅ Fill out a **Study Survey** (course, hours, mood, notes)
- 📊 See **interactive visualizations** of your study time
- 🎯 Track **weekly focus** from JSON data
""")

# Metric = number of rows in CSV (study entries)
rows = 0
if os.path.exists("data.csv") and os.path.getsize("data.csv") > 0:
    try:
        rows = len(pd.read_csv("data.csv", on_bad_lines="skip"))
    except Exception:
        rows = 0
st.metric("📝 Study Sessions Logged", value=rows, delta="from survey")

st.markdown("---")
st.header("🧭 What's Inside")
st.write("""
1. **Survey** — Record a study session (course, hours, mood, notes).  
2. **Visuals** — Interactive charts for hours and mood.  
3. **Focus** — Static chart from JSON showing weekly focus split.
""")

with st.expander("📝 More about this project"):
    st.write("""
    This dashboard demonstrates:
    - Using a **CSV** file to store survey responses  
    - Using a **JSON** file for weekly focus areas  
    - Building **interactive visuals** with Plotly & Streamlit
    """)

fav = st.selectbox(
    "Pick a course you enjoy (just for fun):",
    ["CS 1301","MATH 1113","ENGL 1101","HIST 2112","HTS 2018","Other"]
)
st.write(f"**Nice!** You picked **{fav}** 📘")

if "welcomed" not in st.session_state:
    st.session_state.welcomed = True
    st.balloons()
    try:
        st.toast("📚 Welcome to the study dashboard!", icon="✅")
    except Exception:
        pass

st.markdown("---")
st.caption("Built with ❤️ using Streamlit")
st.sidebar.success("Use the sidebar to navigate between pages!")
