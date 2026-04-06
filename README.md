# 🚀 Smart Job Recommendation System

## 📌 Overview
The **Smart Job Recommendation System** is an AI-based web application that suggests suitable job domains and roles based on a user’s skills.

It analyzes user input skills, matches them with a predefined dataset, and provides:
- 🎯 Best matching domain  
- 📊 Match accuracy  
- 💼 Suggested job roles  
- 📈 Skill gap analysis  

---

## 🧠 How It Works

1. User enters skills (comma-separated)
2. System normalizes skills (handles synonyms like `py → python`)
3. Matches skills with dataset (`skills_job_match.csv`)
4. Calculates accuracy for each domain
5. Displays:
   - Best match
   - Accuracy graph
   - Missing skills to learn

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- CSV Dataset

---

## 📂 Project Structure

