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
        return result, "Students who haven't submitted homework:"
    
    elif "performance" in q or "quiz" in q:
        last_week = datetime.now() - timedelta(days=7)
        result = data[data["quiz_date"] >= last_week]
        return result, "Recent performance data:"
    
    elif "upcoming" in q or "next week" in q:
        next_week = datetime.now() + timedelta(days=7)
        result = data[data["quiz_date"] >= next_week]
        return result, "Upcoming quizzes:"
    
    else:
        return pd.DataFrame(), "Sorry, I didn't understand that question."


def main():
    print("Welcome to Dumroo.ai Assignment Demo 🎯")
    print("Admins available: north_admin | west_admin")
    username = input("Enter admin username: ").strip()

    if username not in admins:
        print("❌ Invalid admin username.")
        return

    admin_profile = admins[username]
    print(f"\n✅ Logged in as: {username} (Grade {admin_profile['grade']}, Region {admin_profile['region']})\n")

    while True:
        question = input("Ask your question (or type 'exit'): ").strip()
        if question.lower() == "exit":
            print("👋 Exiting. Goodbye!")
            break

        result, message = answer_question(question, admin_profile)
        print("\n" + message)
        if result.empty:
            print("No matching records found.\n")
        else:
            print(result[["student_name", "grade", "region", "homework_submitted", "quiz_score", "quiz_date"]], "\n")

if __name__ == "__main__":
    main()
