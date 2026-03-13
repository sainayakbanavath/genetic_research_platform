import pandas as pd
import numpy as np
import json
import joblib
import os

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
from sklearn.preprocessing import LabelEncoder


DATASET_PATH = "data/opensnp_dataset.csv"

MODEL_RF = "models/random_forest.pkl"
MODEL_XGB = "models/extra_trees.pkl"
METRICS_FILE = "models/metrics.json"


def load_dataset():

    print("Loading dataset...")

    df = pd.read_csv(DATASET_PATH)

    X = df.drop("label", axis=1)

    y = df["label"]

    encoder = LabelEncoder()

    y_encoded = encoder.fit_transform(y)

    return X, y_encoded, encoder


def train_models():

    X, y, encoder = load_dataset()

    print("Splitting dataset...")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    print("Training Random Forest...")

    rf = RandomForestClassifier(
        n_estimators=300,
        max_depth=10,
        min_samples_split=5,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )

    rf.fit(X_train, y_train)

    print("Training Extra Trees (XGBoost fallback)...")

    xgb = ExtraTreesClassifier(
        n_estimators=300,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )

    xgb.fit(X_train, y_train)

    print("Evaluating models...")

    y_pred = rf.predict(X_test)
    y_prob = rf.predict_proba(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average="weighted")
    recall = recall_score(y_test, y_pred, average="weighted")
    f1 = f1_score(y_test, y_pred, average="weighted")

    try:
        roc_auc = roc_auc_score(y_test, y_prob, multi_class="ovr")
    except:
        roc_auc = 0

    cm = confusion_matrix(y_test, y_pred)

    print("Cross validation...")

    cv_scores = cross_val_score(rf, X, y, cv=5)

    metrics = {
        "accuracy": float(accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
        "roc_auc": float(roc_auc),
        "cv_mean": float(cv_scores.mean()),
        "cv_std": float(cv_scores.std()),
        "confusion_matrix": cm.tolist(),
        "feature_importance": rf.feature_importances_.tolist(),
        "n_train": int(len(X_train)),
        "n_test": int(len(X_test))
    }

    os.makedirs("models", exist_ok=True)

    print("Saving models...")

    joblib.dump(rf, MODEL_RF)
    joblib.dump(xgb, MODEL_XGB)

    with open(METRICS_FILE, "w") as f:
        json.dump(metrics, f, indent=4)

    print("Training complete!")

    print("\nAccuracy:", accuracy)
    print("CV Mean:", cv_scores.mean())


if __name__ == "__main__":

    train_models()