# 🌍 Quiz World — Smart Quiz Web Application

A beautiful, feature-rich quiz platform built with Python + Streamlit.

---

## ✨ Features

| Feature | Details |
|---|---|
| 🔐 Auth | Signup / Login with hashed passwords |
| 🤖 ML Difficulty | scikit-learn recommends difficulty based on age & history |
| 🎯 Categories | General Knowledge · Funny Riddles · Subject Knowledge |
| ⚡ Difficulty | Easy / Medium / Hard |
| ⏱ Timer | Countdown per quiz (30s × number of questions) |
| 📊 Progress | Progress bar + question counter |
| 🏆 Leaderboard | Top scores by category |
| 📈 Analytics | Score history charts with Plotly |
| 🎓 Certificate | Downloadable HTML certificate |

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
streamlit run app.py
```

### 3. Open your browser
Streamlit will open automatically at **http://localhost:8501**

---

## 📁 Project Structure

```
quiz_world/
│
├── app.py                  ← Main Streamlit application
├── requirements.txt        ← Python dependencies
├── README.md
│
├── data/
│   ├── questions.csv       ← 50 questions across 3 categories
│   ├── users.csv           ← Registered users (hashed passwords)
│   └── scores.csv          ← Quiz scores & history
│
└── utils/
    ├── db.py               ← Database operations (CSV-based)
    ├── ml.py               ← ML difficulty recommender (scikit-learn)
    ├── certificate.py      ← HTML certificate generator
    └── styles.py           ← Global CSS & theme constants
```

---

## 👤 Default Test Account

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `admin` |

---

## 🎮 How to Play

1. **Register** or use the test account
2. Click **Take Quiz** in the sidebar
3. Choose a **category** and **difficulty**
4. Answer 10 questions before the timer runs out
5. View your **results** and **review answers**
6. Check the **Leaderboard** and get your **Certificate**!

---

## 🧠 Age-Based Question Filtering

| Age Group | Suggested Difficulty |
|---|---|
| 8 – 12 | Easy (simple riddles, basic facts) |
| 13 – 18 | Medium (school subjects, general knowledge) |
| 18+ | Hard (advanced topics) |

The ML model (`scikit-learn RandomForestClassifier`) refines this suggestion based on your past performance.

---

## 🛠 Tech Stack

- **Backend**: Python 3.10+
- **Frontend**: Streamlit
- **ML**: scikit-learn (RandomForestClassifier)
- **Charts**: Plotly
- **Database**: CSV files (zero-config)
- **Certificates**: Generated HTML (downloadable)
