# Dumroo.ai Developer Assignment — Md Azizul Islam

## 🎯 Project Overview
This project is a simple AI-powered query system that allows Admins to ask questions in plain English and view filtered student data from a structured CSV file.

It demonstrates **basic natural language querying** and **role-based access control**, as required in the Dumroo.ai assignment.



## 🧠 Features
- 🗣️ Natural English query handling (keyword-based)
- 🔐 Role-based access (Admin sees only their Grade & Region)
- 📁 Data stored in a CSV file (no database)
- 🌐 Streamlit-based web interface
- 🧰 Lightweight and beginner-friendly (only Python + Pandas + Streamlit)

---

## ⚙️ Tech Stack
- **Python 3**
- **Pandas**
- **Streamlit**

---

## 🗂️ Folder Structure
dumroo-ai-assignment/
├─ data/
│ └─ students.csv
├─ app.py # Terminal-based version
├─ app_streamlit.py # Streamlit web version



## 🚀 How to Run

### 1️⃣ Install dependencies

pip install pandas streamlit

2️⃣ Run terminal version
python app.py

3️⃣ Run Streamlit version
streamlit run app_streamlit.py

Then open your browser → http://localhost:8501


Example Queries

You can ask:

Which students haven't submitted their homework?

Show me performance data

List upcoming quizzes






Author

Md Azizul Islam
B.Tech (CSE, 2026)
mdazizul8741@gmail.com

