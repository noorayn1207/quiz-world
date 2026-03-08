"""
ML-based difficulty recommender using scikit-learn.
Trains on past scores to predict the best difficulty level for a user.
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

DIFFICULTY_MAP = {"easy": 0, "medium": 1, "hard": 2}
REV_DIFF_MAP = {0: "easy", 1: "medium", 2: "hard"}

def recommend_difficulty(username: str, age: int, category: str) -> str:
    """Return a recommended difficulty string based on past performance."""
    try:
        df = pd.read_csv(os.path.join(DATA_DIR, "scores.csv"))
        user_df = df[df["username"] == username]

        if len(user_df) < 3:
            # Not enough history → age-based default
            return _age_default(age)

        # Build feature matrix
        df["diff_enc"] = df["difficulty"].map(DIFFICULTY_MAP)
        cat_enc = LabelEncoder()
        df["cat_enc"] = cat_enc.fit_transform(df["category"])

        X = df[["diff_enc", "cat_enc", "score"]].values
        y = np.clip(df["diff_enc"].values + (df["score"] >= 80).astype(int) - (df["score"] < 50).astype(int), 0, 2)

        clf = RandomForestClassifier(n_estimators=50, random_state=42)
        clf.fit(X, y)

        # Predict for this user's last attempt in category
        cat_val = cat_enc.transform([category])[0] if category in cat_enc.classes_ else 0
        last = user_df.sort_values("date").iloc[-1]
        diff_val = DIFFICULTY_MAP.get(last["difficulty"], 1)
        score_val = last["score"]

        pred = clf.predict([[diff_val, cat_val, score_val]])[0]
        return REV_DIFF_MAP.get(int(pred), "medium")

    except Exception:
        return _age_default(age)

def _age_default(age: int) -> str:
    if age <= 12:
        return "easy"
    elif age <= 18:
        return "medium"
    return "hard"
