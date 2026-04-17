"""
train_model.py
==============
Trains a Random Forest classifier on the disease-symptom dataset,
evaluates it, and saves the model + label encoder to disk.
Run once before starting the Flask app:  python train_model.py
"""

import os
import pickle
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# ── 1. Load dataset ──────────────────────────────────────────────────────────
df = pd.read_csv("dataset/disease_symptoms.csv")
print(f"[INFO] Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ── 2. Separate features (X) and target (y) ──────────────────────────────────
SYMPTOM_COLS = [c for c in df.columns if c != "disease"]
X = df[SYMPTOM_COLS].values
y_raw = df["disease"].values

# ── 3. Encode string labels → integers ───────────────────────────────────────
le = LabelEncoder()
y = le.fit_transform(y_raw)
print(f"[INFO] Classes: {list(le.classes_)}")

# ── 4. Train / test split (80 / 20) ──────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# ── 5. Train Random Forest ────────────────────────────────────────────────────
clf = RandomForestClassifier(
    n_estimators=200,   # 200 trees for stability
    max_depth=None,
    random_state=42,
    n_jobs=-1
)
clf.fit(X_train, y_train)
print("[INFO] Model trained successfully.")

# ── 6. Evaluate ───────────────────────────────────────────────────────────────
y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"\n[RESULT] Test Accuracy: {acc * 100:.2f}%")
print("\n[RESULT] Classification Report:")
print(classification_report(y_test, y_pred, target_names=le.classes_))

# ── 7. Save model + encoder + feature names ───────────────────────────────────
os.makedirs("models", exist_ok=True)

with open("models/disease_model.pkl", "wb") as f:
    pickle.dump(clf, f)

with open("models/label_encoder.pkl", "wb") as f:
    pickle.dump(le, f)

with open("models/symptom_columns.pkl", "wb") as f:
    pickle.dump(SYMPTOM_COLS, f)

print("\n[INFO] Model saved to models/disease_model.pkl")
print("[INFO] Label encoder saved to models/label_encoder.pkl")
print("[INFO] Symptom columns saved to models/symptom_columns.pkl")
print("\n[DONE] Training complete. You can now run: python app.py")
