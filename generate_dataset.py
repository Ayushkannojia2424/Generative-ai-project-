"""
Dataset Generator for AI Health Report Generator
Generates a comprehensive disease-symptom dataset with 1200+ rows
"""

import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

# ─── Disease definitions with symptom probabilities ───────────────────────────
# Each disease has a list of (symptom, probability_of_having_it)
DISEASES = {
    "Flu": {
        "fever": 0.95, "cough": 0.85, "headache": 0.80, "fatigue": 0.90,
        "body_pain": 0.85, "sore_throat": 0.70, "runny_nose": 0.75,
        "chills": 0.80, "nausea": 0.40, "vomiting": 0.30,
        "diarrhea": 0.20, "chest_pain": 0.10, "shortness_of_breath": 0.15,
        "loss_of_appetite": 0.60, "sweating": 0.70, "dizziness": 0.40,
        "rash": 0.05, "joint_pain": 0.50, "eye_pain": 0.30, "sneezing": 0.60
    },
    "Common Cold": {
        "fever": 0.30, "cough": 0.80, "headache": 0.50, "fatigue": 0.60,
        "body_pain": 0.30, "sore_throat": 0.85, "runny_nose": 0.95,
        "chills": 0.30, "nausea": 0.10, "vomiting": 0.05,
        "diarrhea": 0.05, "chest_pain": 0.05, "shortness_of_breath": 0.10,
        "loss_of_appetite": 0.30, "sweating": 0.10, "dizziness": 0.15,
        "rash": 0.02, "joint_pain": 0.10, "eye_pain": 0.20, "sneezing": 0.90
    },
    "Malaria": {
        "fever": 0.98, "cough": 0.20, "headache": 0.90, "fatigue": 0.90,
        "body_pain": 0.80, "sore_throat": 0.10, "runny_nose": 0.05,
        "chills": 0.95, "nausea": 0.80, "vomiting": 0.70,
        "diarrhea": 0.40, "chest_pain": 0.20, "shortness_of_breath": 0.20,
        "loss_of_appetite": 0.80, "sweating": 0.90, "dizziness": 0.70,
        "rash": 0.05, "joint_pain": 0.60, "eye_pain": 0.30, "sneezing": 0.05
    },
    "Typhoid": {
        "fever": 0.98, "cough": 0.30, "headache": 0.85, "fatigue": 0.90,
        "body_pain": 0.70, "sore_throat": 0.20, "runny_nose": 0.10,
        "chills": 0.60, "nausea": 0.75, "vomiting": 0.60,
        "diarrhea": 0.60, "chest_pain": 0.15, "shortness_of_breath": 0.20,
        "loss_of_appetite": 0.90, "sweating": 0.70, "dizziness": 0.60,
        "rash": 0.40, "joint_pain": 0.40, "eye_pain": 0.20, "sneezing": 0.10
    },
    "Dengue": {
        "fever": 0.98, "cough": 0.20, "headache": 0.95, "fatigue": 0.90,
        "body_pain": 0.95, "sore_throat": 0.10, "runny_nose": 0.10,
        "chills": 0.60, "nausea": 0.80, "vomiting": 0.70,
        "diarrhea": 0.30, "chest_pain": 0.20, "shortness_of_breath": 0.15,
        "loss_of_appetite": 0.85, "sweating": 0.70, "dizziness": 0.70,
        "rash": 0.75, "joint_pain": 0.95, "eye_pain": 0.85, "sneezing": 0.05
    },
    "Migraine": {
        "fever": 0.05, "cough": 0.05, "headache": 0.98, "fatigue": 0.70,
        "body_pain": 0.20, "sore_throat": 0.05, "runny_nose": 0.10,
        "chills": 0.10, "nausea": 0.75, "vomiting": 0.50,
        "diarrhea": 0.05, "chest_pain": 0.05, "shortness_of_breath": 0.10,
        "loss_of_appetite": 0.60, "sweating": 0.20, "dizziness": 0.70,
        "rash": 0.02, "joint_pain": 0.10, "eye_pain": 0.80, "sneezing": 0.05
    },
    "Allergy": {
        "fever": 0.10, "cough": 0.70, "headache": 0.50, "fatigue": 0.50,
        "body_pain": 0.15, "sore_throat": 0.40, "runny_nose": 0.90,
        "chills": 0.05, "nausea": 0.20, "vomiting": 0.10,
        "diarrhea": 0.10, "chest_pain": 0.10, "shortness_of_breath": 0.40,
        "loss_of_appetite": 0.20, "sweating": 0.05, "dizziness": 0.20,
        "rash": 0.60, "joint_pain": 0.10, "eye_pain": 0.70, "sneezing": 0.95
    },
    "Pneumonia": {
        "fever": 0.90, "cough": 0.95, "headache": 0.60, "fatigue": 0.90,
        "body_pain": 0.70, "sore_throat": 0.30, "runny_nose": 0.20,
        "chills": 0.75, "nausea": 0.50, "vomiting": 0.30,
        "diarrhea": 0.20, "chest_pain": 0.85, "shortness_of_breath": 0.90,
        "loss_of_appetite": 0.80, "sweating": 0.70, "dizziness": 0.50,
        "rash": 0.05, "joint_pain": 0.30, "eye_pain": 0.15, "sneezing": 0.20
    },
    "Gastroenteritis": {
        "fever": 0.50, "cough": 0.05, "headache": 0.50, "fatigue": 0.80,
        "body_pain": 0.50, "sore_throat": 0.10, "runny_nose": 0.05,
        "chills": 0.40, "nausea": 0.95, "vomiting": 0.90,
        "diarrhea": 0.95, "chest_pain": 0.10, "shortness_of_breath": 0.10,
        "loss_of_appetite": 0.90, "sweating": 0.40, "dizziness": 0.60,
        "rash": 0.05, "joint_pain": 0.20, "eye_pain": 0.10, "sneezing": 0.05
    },
    "Hypertension": {
        "fever": 0.05, "cough": 0.10, "headache": 0.75, "fatigue": 0.60,
        "body_pain": 0.30, "sore_throat": 0.05, "runny_nose": 0.05,
        "chills": 0.05, "nausea": 0.40, "vomiting": 0.20,
        "diarrhea": 0.05, "chest_pain": 0.50, "shortness_of_breath": 0.50,
        "loss_of_appetite": 0.30, "sweating": 0.40, "dizziness": 0.80,
        "rash": 0.02, "joint_pain": 0.15, "eye_pain": 0.40, "sneezing": 0.02
    },
    "Diabetes": {
        "fever": 0.10, "cough": 0.10, "headache": 0.50, "fatigue": 0.85,
        "body_pain": 0.40, "sore_throat": 0.05, "runny_nose": 0.05,
        "chills": 0.10, "nausea": 0.40, "vomiting": 0.20,
        "diarrhea": 0.20, "chest_pain": 0.20, "shortness_of_breath": 0.30,
        "loss_of_appetite": 0.30, "sweating": 0.50, "dizziness": 0.60,
        "rash": 0.20, "joint_pain": 0.40, "eye_pain": 0.40, "sneezing": 0.02
    },
    "Asthma": {
        "fever": 0.20, "cough": 0.90, "headache": 0.30, "fatigue": 0.70,
        "body_pain": 0.20, "sore_throat": 0.20, "runny_nose": 0.40,
        "chills": 0.10, "nausea": 0.20, "vomiting": 0.10,
        "diarrhea": 0.05, "chest_pain": 0.70, "shortness_of_breath": 0.95,
        "loss_of_appetite": 0.30, "sweating": 0.30, "dizziness": 0.40,
        "rash": 0.05, "joint_pain": 0.10, "eye_pain": 0.15, "sneezing": 0.50
    },
}

SYMPTOMS = [
    "fever", "cough", "headache", "fatigue", "body_pain", "sore_throat",
    "runny_nose", "chills", "nausea", "vomiting", "diarrhea", "chest_pain",
    "shortness_of_breath", "loss_of_appetite", "sweating", "dizziness",
    "rash", "joint_pain", "eye_pain", "sneezing"
]

def generate_row(disease, probs):
    row = {}
    for symptom in SYMPTOMS:
        p = probs.get(symptom, 0.05)
        row[symptom] = 1 if random.random() < p else 0
    row["disease"] = disease
    return row

# Generate ~100 rows per disease → ~1200 total
rows = []
for disease, probs in DISEASES.items():
    for _ in range(100):
        rows.append(generate_row(disease, probs))

random.shuffle(rows)
df = pd.DataFrame(rows)
df.to_csv("/home/claude/ai_health_report/dataset/disease_symptoms.csv", index=False)
print(f"Dataset generated: {len(df)} rows, {len(df.columns)} columns")
print(df["disease"].value_counts())
