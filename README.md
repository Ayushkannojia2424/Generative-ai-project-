# AI Health Report Generator 🏥

A complete Machine Learning + Generative AI project for disease prediction and health report generation.
Built with Python, Flask, scikit-learn, Bootstrap 5.  **No external APIs required.**

---

## 📂 Folder Structure

```
ai_health_report/
├── app.py                   ← Flask backend
├── train_model.py           ← Run once to train the ML model
├── report_generator.py      ← Generative AI (template + Markov chain)
├── README.md
│
├── dataset/
│   ├── generate_dataset.py  ← Creates disease_symptoms.csv
│   └── disease_symptoms.csv ← 1,200-row symptom dataset
│
├── models/
│   ├── disease_model.pkl    ← Saved Random Forest model
│   ├── label_encoder.pkl    ← Disease name encoder
│   └── symptom_columns.pkl  ← Feature order
│
├── templates/               ← Jinja2 HTML pages
│   ├── base.html
│   ├── index.html           ← Home page
│   ├── predict.html         ← Symptom form + results
│   ├── about.html           ← Project explanation + Viva Q&A
│   └── contact.html
│
└── static/
    ├── css/style.css        ← Light-theme styles
    └── js/predict.js        ← AJAX + result rendering
```

---

## ⚙️ Setup Guide (Step by Step)

### Step 1 – Prerequisites

Make sure you have Python 3.8+ installed.

```bash
python --version
```

### Step 2 – Install Dependencies

```bash
pip install flask pandas numpy scikit-learn
```

### Step 3 – Generate the Dataset (skip if CSV already exists)

```bash
cd ai_health_report
python dataset/generate_dataset.py
```

This creates `dataset/disease_symptoms.csv` with 1,200 rows.

### Step 4 – Train the ML Model

```bash
python train_model.py
```

This will:
- Load the dataset
- Train a Random Forest with 200 trees
- Print accuracy and classification report
- Save model files to `models/`

### Step 5 – Run the Flask App

```bash
python app.py
```

### Step 6 – Open in Browser

Visit: **http://127.0.0.1:5000**

---

## 🧠 ML Model Details

| Property | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Trees | 200 (n_estimators) |
| Training samples | 960 (80%) |
| Test samples | 240 (20%) |
| Features | 20 binary symptom columns |
| Target | 12 disease classes |
| Encoding | LabelEncoder |
| Split | Stratified 80/20 |

---

## 🤖 Generative AI Details

Two NLP techniques used (no external API):

1. **Template-Based Generation** – A knowledge base stores causes, symptoms,
   precautions, and remedies for all 12 diseases. Reports are assembled dynamically.

2. **Markov Chain Text Generation** – A bigram Markov chain is built from seed
   medical text. It generates naturally varied introductory sentences for each report.

---

## 🦠 Detectable Diseases

Flu, Common Cold, Malaria, Typhoid, Dengue, Migraine, Allergy,
Pneumonia, Gastroenteritis, Hypertension, Diabetes, Asthma

---

## ⚠️ Disclaimer

This tool is for **educational and demonstration purposes only**.
It is not a substitute for professional medical advice, diagnosis, or treatment.
Always consult a qualified healthcare provider.
