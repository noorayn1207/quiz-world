import pandas as pd
import os
import hashlib
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

def get_path(filename):
    return os.path.join(DATA_DIR, filename)

# ── Auth ──────────────────────────────────────────────────────────────────────

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password, name, age, email) -> dict:
    df = pd.read_csv(get_path("users.csv"))
    if username in df["username"].values:
        return {"success": False, "message": "Username already exists."}
    new_row = {
        "username": username,
        "password": hash_password(password),
        "name": name,
        "age": int(age),
        "email": email,
        "created_at": datetime.now().strftime("%Y-%m-%d"),
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(get_path("users.csv"), index=False)
    return {"success": True, "message": "Account created successfully!"}

def login_user(username, password) -> dict:
    df = pd.read_csv(get_path("users.csv"))
    user = df[df["username"] == username]
    if user.empty:
        return {"success": False, "message": "Username not found."}
    if user.iloc[0]["password"] != hash_password(password):
        return {"success": False, "message": "Incorrect password."}
    return {"success": True, "user": user.iloc[0].to_dict()}

# ── Questions ─────────────────────────────────────────────────────────────────

def get_questions(category: str, difficulty: str, age: int, n: int = 10) -> pd.DataFrame:
    df = pd.read_csv(get_path("questions.csv"))
    df = df[(df["category"] == category) &
            (df["difficulty"] == difficulty) &
            (df["age_min"] <= age) &
            (df["age_max"] >= age)]
    if len(df) < n:
        # relax age filter if not enough questions
        df = pd.read_csv(get_path("questions.csv"))
        df = df[(df["category"] == category) & (df["difficulty"] == difficulty)]
    return df.sample(min(n, len(df))).reset_index(drop=True)

# ── Scores ────────────────────────────────────────────────────────────────────

def save_score(username, name, category, difficulty, score, correct, total, time_taken):
    df = pd.read_csv(get_path("scores.csv"))
    new_row = {
        "username": username,
        "name": name,
        "category": category,
        "difficulty": difficulty,
        "score": round(score, 1),
        "correct": correct,
        "total": total,
        "time_taken": time_taken,
        "date": datetime.now().strftime("%Y-%m-%d"),
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(get_path("scores.csv"), index=False)

def get_leaderboard(category: str = "All", n: int = 10) -> pd.DataFrame:
    df = pd.read_csv(get_path("scores.csv"))
    if category != "All":
        df = df[df["category"] == category]
    df = df.sort_values("score", ascending=False).drop_duplicates(subset=["username", "category"])
    return df.head(n).reset_index(drop=True)

def get_user_scores(username: str) -> pd.DataFrame:
    df = pd.read_csv(get_path("scores.csv"))
    return df[df["username"] == username].sort_values("date", ascending=False)
