import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

df = pd.read_csv("data/students.csv", parse_dates=["quiz_date"])

admins = {
    "north_admin": {"grade": 8, "region": "North"},
    "west_admin": {"grade": 9, "region": "West"}
}


def apply_role_scope(df, admin_profile):
    return df[(df["grade"] == admin_profile["grade"]) & (df["region"] == admin_profile["region"])]


def answer_question(question, admin_profile):
    data = apply_role_scope(df, admin_profile)
    q = question.lower()

    if "haven't submitted" in q or "not submitted" in q:
        result = data[data["homework_submitted"] == "no"]
        message = "Students who haven't submitted homework:"
    elif "performance" in q or "quiz" in q:
        last_week = datetime.now() - timedelta(days=7)
        result = data[data["quiz_date"] >= last_week]
        message = "Recent performance data:"
    elif "upcoming" in q or "next week" in q:
        next_week = datetime.now() + timedelta(days=7)
        result = data[data["quiz_date"] >= next_week]
        message = "Upcoming quizzes:"
    else:
        result = pd.DataFrame()
        message = "Sorry, I didn't understand that question."
    return result, message


st.set_page_config(page_title="Dumroo.ai Assignment", layout="wide")
st.title("🎯 Dumroo.ai Admin Query Demo")

st.sidebar.header("Select Admin User")
admin_choice = st.sidebar.selectbox("Choose Admin", list(admins.keys()))
admin_profile = admins[admin_choice]

st.write(f"**Logged in as:** {admin_choice} (Grade {admin_profile['grade']}, Region {admin_profile['region']})")

question = st.text_input("Ask your question in plain English:")

if st.button("Run Query"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        result, message = answer_question(question, admin_profile)
        st.write(f"### {message}")
        if result.empty:
            st.info("No matching records found.")
        else:
            st.dataframe(result)

st.markdown("---")
st.markdown("**Example queries:**")
st.markdown("""
- Which students haven't submitted their homework?  
- Show me performance data  
- List upcoming quizzes
""")
