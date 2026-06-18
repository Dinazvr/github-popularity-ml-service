from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from backend.database import save_training_result

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = BASE_DIR / "data" / "github_repositories.csv"
MODELS_DIR = BASE_DIR / "models"


def train_model(model_name="github_popularity_model"):
    df = pd.read_csv(DATA_PATH)

    stars_border = df["stars"].quantile(0.75)
    df["is_popular"] = (df["stars"] >= stars_border).astype(int)

    features = [
        "forks",
        "watchers",
        "open_issues",
        "closed_issues",
        "open_pull_requests",
        "merged_pull_requests",
        "contributors",
        "commits",
        "releases",
        "readme_length",
        "has_ci",
        "test_coverage",
        "has_code_of_conduct",
        "has_contributing_guide",
        "has_wiki",
        "has_pages",
        "has_discussions",
        "is_archived",
        "is_fork",
        "size_kb",
        "language",
        "license",
        "default_branch"
    ]

    df = df[features + ["is_popular"]]

    df["test_coverage"] = df["test_coverage"].fillna(0)
    df["license"] = df["license"].fillna("unknown")

    X = df.drop("is_popular", axis=1)
    y = df["is_popular"]

    X = pd.get_dummies(X, drop_first=True)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    MODELS_DIR.mkdir(exist_ok=True)

    model_path = MODELS_DIR / f"{model_name}.pkl"

    joblib.dump({
        "model": model,
        "columns": X.columns.tolist()
    }, model_path)

    save_training_result(model_name, round(accuracy, 4), len(df))

    return {
        "model_name": model_name,
        "accuracy": round(accuracy, 4),
        "rows_count": len(df),
        "model_path": str(model_path)
    }