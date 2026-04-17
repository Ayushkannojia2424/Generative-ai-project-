"""
app.py  –  AI Health Report Generator
======================================
Flask backend that:
  1. Loads the pre-trained Random Forest model
  2. Accepts symptom input from the web form
  3. Predicts disease + confidence score
  4. Calls report_generator to build a detailed health report
  5. Returns JSON (for AJAX) and rendered HTML pages

Run:  python app.py
Visit: http://127.0.0.1:5000
"""

import pickle
import json
from flask import Flask, render_template, request, jsonify
from report_generator import generate_report

# ── Initialise Flask app ──────────────────────────────────────────────────────
app = Flask(__name__)

# ── Load saved ML model artefacts ─────────────────────────────────────────────
with open("models/disease_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/label_encoder.pkl", "rb") as f:
    le = pickle.load(f)

with open("models/symptom_columns.pkl", "rb") as f:
    SYMPTOM_COLS = pickle.load(f)  # ordered list of feature names

# ── Symptom display names (shown in the form) ─────────────────────────────────
SYMPTOM_DISPLAY = {s: s.replace("_", " ").title() for s in SYMPTOM_COLS}


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    """Landing page"""
    return render_template("index.html")


@app.route("/predict", methods=["GET"])
def predict_page():
    """Symptom selection form"""
    return render_template("predict.html",
                           symptoms=SYMPTOM_COLS,
                           symptom_display=SYMPTOM_DISPLAY)


@app.route("/predict", methods=["POST"])
def predict():
    """
    Receive symptom checkboxes, run the ML model, generate report, return JSON.
    Expected body: { "symptoms": ["fever", "cough", ...] }
    """
    data = request.get_json(silent=True) or {}
    selected = data.get("symptoms", [])

    # Build feature vector in the correct column order
    feature_vec = [1 if s in selected else 0 for s in SYMPTOM_COLS]

    # ── ML Prediction ──────────────────────────────────────────────────────
    proba = model.predict_proba([feature_vec])[0]       # probability per class
    pred_idx = proba.argmax()
    predicted_disease = le.inverse_transform([pred_idx])[0]
    confidence = float(proba[pred_idx])

    # Top-3 probabilities for the result card
    top3_indices = proba.argsort()[::-1][:3]
    top3 = [
        {"disease": le.inverse_transform([i])[0], "prob": round(float(proba[i]) * 100, 1)}
        for i in top3_indices
    ]

    # ── Generative AI Report ───────────────────────────────────────────────
    report = generate_report(predicted_disease, confidence, selected)

    return jsonify({
        "success": True,
        "predicted_disease": predicted_disease,
        "confidence": round(confidence * 100, 1),
        "top3": top3,
        "report": report,
    })


@app.route("/result")
def result():
    """Result display page (populated by JS after AJAX call)"""
    return render_template("result.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)
