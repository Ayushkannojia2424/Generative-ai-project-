"""
report_generator.py
===================
Generative AI module – NO external API used.
Uses two approaches:
  1. Rich template-based generation (structured, always readable)
  2. Markov-chain text variation (adds natural language diversity)
"""

import random
import re

# ─── Disease Knowledge Base ────────────────────────────────────────────────────
DISEASE_INFO = {
    "Flu": {
        "full_name": "Influenza (Flu)",
        "description": (
            "Influenza is a highly contagious viral respiratory illness caused by "
            "influenza viruses A, B, or C. It spreads primarily through respiratory "
            "droplets and can affect people of all ages."
        ),
        "causes": [
            "Influenza A, B, or C virus infection",
            "Close contact with an infected person",
            "Touching contaminated surfaces then touching face",
            "Weakened immune system",
            "Seasonal changes lowering immunity",
        ],
        "symptoms": [
            "High fever (100–104°F)",
            "Severe body aches and muscle pain",
            "Persistent dry cough",
            "Extreme fatigue and weakness",
            "Headache and chills",
            "Sore throat and runny nose",
        ],
        "precautions": [
            "Get annual flu vaccination",
            "Wash hands frequently with soap for at least 20 seconds",
            "Avoid close contact with infected individuals",
            "Cover mouth and nose when coughing or sneezing",
            "Stay home and rest until fever-free for 24 hours",
            "Disinfect commonly touched surfaces regularly",
        ],
        "remedies": [
            "Rest completely and avoid strenuous activity",
            "Drink plenty of warm fluids (water, herbal tea, broth)",
            "Take paracetamol or ibuprofen for fever and pain relief",
            "Use saline nasal spray for congestion relief",
            "Gargle with warm salt water for sore throat",
            "Antiviral medications (oseltamivir) if prescribed within 48 hours",
        ],
        "when_to_see_doctor": "If fever exceeds 104°F, breathing difficulty arises, or symptoms worsen after 3–5 days.",
        "recovery_time": "5–7 days for most healthy adults",
        "severity": "Moderate",
    },
    "Common Cold": {
        "full_name": "Common Cold (Viral Rhinitis)",
        "description": (
            "The common cold is a mild viral infection of the upper respiratory tract, "
            "primarily caused by rhinoviruses. It is the most frequent infectious disease "
            "in humans, with adults averaging 2–3 colds per year."
        ),
        "causes": [
            "Over 200 different viruses, mainly rhinoviruses",
            "Direct contact with infected secretions",
            "Breathing in airborne droplets from an infected person",
            "Touching eyes, nose, or mouth after contact with contaminated surfaces",
            "Low immunity and cold weather exposure",
        ],
        "symptoms": [
            "Runny or stuffy nose",
            "Sneezing and mild cough",
            "Mild sore throat",
            "Low-grade fever (rare in adults)",
            "Mild fatigue and body aches",
            "Watery eyes",
        ],
        "precautions": [
            "Wash hands regularly, especially before eating",
            "Avoid touching your face with unwashed hands",
            "Maintain distance from people who are sick",
            "Boost immunity with vitamin C-rich foods",
            "Keep living spaces well-ventilated",
            "Use tissues and discard them immediately",
        ],
        "remedies": [
            "Rest and sleep adequately",
            "Stay hydrated with warm liquids",
            "Honey and ginger tea to soothe throat",
            "Steam inhalation to clear nasal passages",
            "Zinc lozenges may reduce duration",
            "OTC decongestants for nasal congestion relief",
        ],
        "when_to_see_doctor": "If symptoms last more than 10 days, fever exceeds 101.3°F, or ear/sinus pain develops.",
        "recovery_time": "7–10 days",
        "severity": "Mild",
    },
    "Malaria": {
        "full_name": "Malaria",
        "description": (
            "Malaria is a life-threatening parasitic disease transmitted to humans "
            "through the bites of infected female Anopheles mosquitoes. It is caused "
            "by Plasmodium parasites and remains one of the world's most serious tropical diseases."
        ),
        "causes": [
            "Plasmodium falciparum, vivax, malariae, or ovale parasite",
            "Bite of an infected female Anopheles mosquito",
            "Blood transfusion from infected donor (rare)",
            "Sharing needles with an infected person",
            "Travel to malaria-endemic regions",
        ],
        "symptoms": [
            "High fever with cycles of chills and sweating",
            "Severe headache",
            "Nausea and vomiting",
            "Muscle pain and fatigue",
            "Anemia and jaundice",
            "Enlarged spleen",
        ],
        "precautions": [
            "Use mosquito nets while sleeping, especially at night",
            "Apply DEET-based insect repellent on exposed skin",
            "Wear long-sleeved clothing in endemic areas",
            "Take antimalarial prophylaxis when traveling",
            "Eliminate standing water near living areas",
            "Install window screens and use mosquito coils",
        ],
        "remedies": [
            "Seek immediate medical attention – malaria requires prescription treatment",
            "Artemisinin-based combination therapies (ACTs) as prescribed",
            "Chloroquine for P. vivax strains (if susceptible)",
            "Stay well-hydrated and take adequate rest",
            "Monitor temperature and report worsening symptoms",
            "Complete the full course of prescribed antimalarials",
        ],
        "when_to_see_doctor": "Immediately – malaria is a medical emergency. Delay can be life-threatening.",
        "recovery_time": "2–4 weeks with proper treatment",
        "severity": "Severe – Requires immediate medical care",
    },
    "Typhoid": {
        "full_name": "Typhoid Fever",
        "description": (
            "Typhoid fever is a bacterial infection caused by Salmonella typhi, "
            "transmitted through contaminated food and water. It remains a significant "
            "public health challenge in developing countries."
        ),
        "causes": [
            "Salmonella typhi bacteria",
            "Drinking contaminated water",
            "Eating food handled by infected individuals",
            "Poor sanitation and hygiene",
            "Consuming raw or undercooked food",
        ],
        "symptoms": [
            "Sustained high fever (103–104°F)",
            "Abdominal pain and bloating",
            "Rose-colored spots on torso (rose spots)",
            "Loss of appetite and weight loss",
            "Constipation or diarrhea",
            "Weakness and malaise",
        ],
        "precautions": [
            "Get typhoid vaccination before travel to endemic areas",
            "Drink only bottled or boiled water",
            "Eat thoroughly cooked hot foods",
            "Avoid raw vegetables and fruits washed in tap water",
            "Practice strict hand hygiene before eating",
            "Avoid street food in high-risk areas",
        ],
        "remedies": [
            "Antibiotic treatment (ciprofloxacin, azithromycin) as prescribed",
            "Adequate fluid intake to prevent dehydration",
            "Soft, easily digestible diet (rice, bananas, toast)",
            "Paracetamol for fever management",
            "Strict bed rest",
            "Complete the full antibiotic course to prevent relapse",
        ],
        "when_to_see_doctor": "As soon as symptoms appear. Untreated typhoid can be fatal.",
        "recovery_time": "3–4 weeks with antibiotics",
        "severity": "Serious – Medical treatment required",
    },
    "Dengue": {
        "full_name": "Dengue Fever",
        "description": (
            "Dengue is a mosquito-borne viral infection caused by dengue virus (DENV), "
            "transmitted by Aedes aegypti and Aedes albopictus mosquitoes. It is one of "
            "the fastest-spreading tropical diseases globally."
        ),
        "causes": [
            "Dengue virus (DENV serotypes 1–4)",
            "Bite of infected Aedes mosquito (primarily daytime biter)",
            "Secondary infection with a different DENV serotype (increases severity risk)",
            "Tropical and subtropical climate exposure",
            "Urban areas with poor mosquito control",
        ],
        "symptoms": [
            "Sudden high fever (104°F)",
            "Severe headache and pain behind the eyes",
            "Intense muscle and joint pain ('breakbone fever')",
            "Skin rash appearing 3–4 days after fever",
            "Nausea and vomiting",
            "Mild bleeding (nose, gums)",
        ],
        "precautions": [
            "Eliminate standing water (flower pots, tires, buckets)",
            "Use mosquito nets and window screens",
            "Apply mosquito repellent throughout the day",
            "Wear protective clothing (long sleeves, pants)",
            "Community fumigation and vector control",
            "Be extra cautious during dengue outbreaks",
        ],
        "remedies": [
            "No specific antiviral treatment; focus on supportive care",
            "Rest and drink plenty of fluids (ORS, coconut water)",
            "Paracetamol for fever – AVOID aspirin and ibuprofen (bleeding risk)",
            "Monitor platelet count regularly",
            "Hospitalization for severe dengue (dengue hemorrhagic fever)",
            "Papaya leaf extract may help increase platelet count (consult doctor)",
        ],
        "when_to_see_doctor": "Immediately if severe abdominal pain, persistent vomiting, or bleeding occurs.",
        "recovery_time": "1–2 weeks for most cases",
        "severity": "Moderate to Severe",
    },
    "Migraine": {
        "full_name": "Migraine Headache",
        "description": (
            "Migraine is a complex neurological condition characterized by recurring "
            "intense headaches, often accompanied by nausea, vomiting, and sensitivity "
            "to light and sound. It affects about 15% of the global population."
        ),
        "causes": [
            "Genetic predisposition and family history",
            "Hormonal changes (especially in women)",
            "Stress, anxiety, and emotional triggers",
            "Certain foods (aged cheese, red wine, caffeine, MSG)",
            "Sleep disturbances and irregular sleep patterns",
            "Bright lights, loud noises, strong smells",
        ],
        "symptoms": [
            "Throbbing or pulsating headache (usually one side)",
            "Nausea and vomiting",
            "Sensitivity to light (photophobia) and sound (phonophobia)",
            "Visual disturbances (aura – zigzag lines, blind spots)",
            "Dizziness and fatigue",
            "Neck stiffness",
        ],
        "precautions": [
            "Keep a migraine diary to identify personal triggers",
            "Maintain a regular sleep schedule",
            "Stay well-hydrated throughout the day",
            "Limit caffeine and alcohol intake",
            "Practice stress management (yoga, meditation)",
            "Avoid skipping meals",
        ],
        "remedies": [
            "Rest in a quiet, dark room during an attack",
            "Apply cold or warm compress to forehead/neck",
            "OTC pain relievers (ibuprofen, naproxen, aspirin) at onset",
            "Triptans (sumatriptan) as prescribed for moderate to severe attacks",
            "Preventive medications if attacks are frequent (beta-blockers, topiramate)",
            "Biofeedback and relaxation therapy",
        ],
        "when_to_see_doctor": "If headaches are new, severe ('thunderclap'), or accompanied by fever/stiff neck/vision loss.",
        "recovery_time": "4–72 hours per episode",
        "severity": "Moderate (varies by individual)",
    },
    "Allergy": {
        "full_name": "Allergic Reaction",
        "description": (
            "Allergies occur when the immune system reacts abnormally to harmless "
            "substances (allergens) such as pollen, dust, pet dander, or certain foods. "
            "They range from mild seasonal nuisances to severe anaphylactic reactions."
        ),
        "causes": [
            "Pollen from trees, grass, and weeds",
            "Dust mites and cockroach droppings",
            "Pet dander (cats, dogs)",
            "Mold spores",
            "Certain foods (nuts, shellfish, dairy, eggs)",
            "Insect stings or medications",
        ],
        "symptoms": [
            "Sneezing and runny nose",
            "Itchy, watery, red eyes",
            "Skin rash, hives, or eczema",
            "Nasal congestion",
            "Coughing and wheezing",
            "Swelling of lips, tongue, or throat (severe)",
        ],
        "precautions": [
            "Identify and avoid personal allergens",
            "Keep windows closed during high pollen season",
            "Use air purifiers with HEPA filters",
            "Wash bedding in hot water weekly",
            "Shower after being outdoors during pollen season",
            "Carry prescribed epinephrine auto-injector if at risk for anaphylaxis",
        ],
        "remedies": [
            "Antihistamines (cetirizine, loratadine) for mild symptoms",
            "Nasal corticosteroid sprays for nasal congestion",
            "Eye drops for allergic conjunctivitis",
            "Allergen immunotherapy (allergy shots) for long-term management",
            "Cold compress for itchy eyes and skin",
            "Saline nasal rinse to flush out allergens",
        ],
        "when_to_see_doctor": "Immediately for anaphylaxis (throat swelling, difficulty breathing, rapid pulse).",
        "recovery_time": "Chronic condition; managed with avoidance and medication",
        "severity": "Mild to Severe (depends on allergen exposure)",
    },
    "Pneumonia": {
        "full_name": "Pneumonia",
        "description": (
            "Pneumonia is an infection that inflames the air sacs in one or both lungs, "
            "which may fill with fluid. It can be caused by bacteria, viruses, or fungi, "
            "and ranges from mild to life-threatening, especially in vulnerable populations."
        ),
        "causes": [
            "Streptococcus pneumoniae bacteria (most common)",
            "Influenza virus, COVID-19, RSV",
            "Fungi (Pneumocystis jirovecii in immunocompromised)",
            "Aspiration of food or liquid",
            "Weakened immune system",
        ],
        "symptoms": [
            "Productive cough with green or yellow mucus",
            "High fever with chills and sweating",
            "Sharp chest pain worsened by breathing",
            "Shortness of breath even at rest",
            "Fatigue and loss of appetite",
            "Confusion (especially in elderly)",
        ],
        "precautions": [
            "Get pneumococcal and flu vaccines",
            "Quit smoking – it damages lung defenses",
            "Practice good hand hygiene",
            "Avoid close contact with respiratory infections",
            "Manage underlying chronic conditions",
            "Strengthen immune system with healthy lifestyle",
        ],
        "remedies": [
            "Antibiotics for bacterial pneumonia (as prescribed)",
            "Antiviral medications for viral pneumonia",
            "Rest and plenty of fluids",
            "Fever and pain management with paracetamol",
            "Hospitalization with IV antibiotics and oxygen for severe cases",
            "Breathing exercises during recovery",
        ],
        "when_to_see_doctor": "Immediately – especially if lips/nails turn blue, breathing is very difficult, or confusion occurs.",
        "recovery_time": "1–3 weeks for mild cases; longer for severe cases",
        "severity": "Serious – Requires medical evaluation",
    },
    "Gastroenteritis": {
        "full_name": "Gastroenteritis (Stomach Flu)",
        "description": (
            "Gastroenteritis is an inflammation of the stomach and intestines, typically "
            "caused by a viral or bacterial infection. Despite being called 'stomach flu,' "
            "it is not related to influenza but is extremely common worldwide."
        ),
        "causes": [
            "Norovirus or rotavirus (most common viral causes)",
            "Salmonella, E. coli, or Campylobacter bacteria",
            "Contaminated food or water",
            "Contact with infected individuals",
            "Inadequate food handling and storage",
        ],
        "symptoms": [
            "Sudden onset of nausea and vomiting",
            "Watery diarrhea (3+ times per day)",
            "Stomach cramps and pain",
            "Low-grade fever",
            "Muscle aches",
            "Dehydration (dry mouth, dark urine)",
        ],
        "precautions": [
            "Wash hands thoroughly before cooking and eating",
            "Cook food to safe internal temperatures",
            "Refrigerate perishables promptly",
            "Avoid sharing utensils with sick individuals",
            "Drink purified or boiled water",
            "Disinfect bathrooms and surfaces used by sick person",
        ],
        "remedies": [
            "Oral rehydration solution (ORS) to replace lost fluids and electrolytes",
            "Rest the stomach – start with clear liquids only",
            "BRAT diet (Bananas, Rice, Applesauce, Toast) as symptoms improve",
            "Avoid dairy, fatty, and spicy foods until recovered",
            "Probiotics to restore gut flora",
            "Antibiotics only if bacterial cause is confirmed by doctor",
        ],
        "when_to_see_doctor": "If vomiting lasts more than 2 days, blood in stool, signs of severe dehydration, or fever > 103°F.",
        "recovery_time": "1–3 days for viral; up to a week for bacterial",
        "severity": "Mild to Moderate",
    },
    "Hypertension": {
        "full_name": "Hypertension (High Blood Pressure)",
        "description": (
            "Hypertension is a chronic condition in which the force of blood against "
            "artery walls is consistently too high (≥130/80 mmHg). Often called the "
            "'silent killer,' it usually has no symptoms but significantly raises risk "
            "of heart disease and stroke."
        ),
        "causes": [
            "Unhealthy diet high in sodium and saturated fats",
            "Physical inactivity and obesity",
            "Excessive alcohol and tobacco use",
            "Chronic stress",
            "Family history and genetic factors",
            "Kidney disease or hormonal disorders (secondary hypertension)",
        ],
        "symptoms": [
            "Severe headache (especially in the morning)",
            "Dizziness and light-headedness",
            "Chest pain or pressure",
            "Shortness of breath",
            "Blurred or double vision",
            "Nosebleeds (in hypertensive crisis)",
        ],
        "precautions": [
            "Reduce sodium intake (less than 2,300 mg/day)",
            "Follow DASH diet (fruits, vegetables, whole grains)",
            "Exercise at least 150 minutes per week",
            "Limit alcohol to 1–2 drinks per day",
            "Quit smoking",
            "Monitor blood pressure at home regularly",
        ],
        "remedies": [
            "ACE inhibitors, ARBs, calcium channel blockers (as prescribed)",
            "Beta-blockers for concurrent heart conditions",
            "Diuretics to reduce fluid buildup",
            "Lifestyle modification is the cornerstone of treatment",
            "Meditation and stress-reduction techniques",
            "Potassium-rich foods (bananas, spinach) help counter sodium",
        ],
        "when_to_see_doctor": "Immediately for readings > 180/120 mmHg with symptoms (hypertensive crisis).",
        "recovery_time": "Lifelong management; not curable but controllable",
        "severity": "Chronic – Requires ongoing management",
    },
    "Diabetes": {
        "full_name": "Diabetes Mellitus",
        "description": (
            "Diabetes is a chronic metabolic disease characterized by elevated blood "
            "glucose levels due to insufficient insulin production (Type 1) or ineffective "
            "insulin use (Type 2). It is a leading cause of blindness, kidney failure, and "
            "cardiovascular disease worldwide."
        ),
        "causes": [
            "Autoimmune destruction of insulin-producing cells (Type 1)",
            "Insulin resistance due to obesity and inactivity (Type 2)",
            "Genetic predisposition",
            "Unhealthy diet high in refined carbohydrates and sugar",
            "Gestational diabetes during pregnancy",
            "Certain medications (corticosteroids)",
        ],
        "symptoms": [
            "Frequent urination (polyuria)",
            "Excessive thirst (polydipsia)",
            "Unexplained weight loss",
            "Extreme fatigue",
            "Blurred vision",
            "Slow-healing wounds and frequent infections",
        ],
        "precautions": [
            "Maintain a healthy body weight",
            "Follow a balanced low-glycemic diet",
            "Exercise at least 30 minutes daily",
            "Monitor blood glucose regularly",
            "Avoid sugary beverages and processed foods",
            "Get regular health checkups (HbA1c, kidney, eye tests)",
        ],
        "remedies": [
            "Insulin therapy for Type 1 diabetes",
            "Metformin and other oral hypoglycemics for Type 2",
            "Continuous glucose monitoring (CGM) devices",
            "Dietary management with a registered dietitian",
            "Regular physical activity to improve insulin sensitivity",
            "Foot care to prevent diabetic neuropathy complications",
        ],
        "when_to_see_doctor": "If blood sugar is consistently > 250 mg/dL, or symptoms of ketoacidosis occur.",
        "recovery_time": "Lifelong management required",
        "severity": "Chronic – Requires continuous care",
    },
    "Asthma": {
        "full_name": "Asthma (Bronchial Asthma)",
        "description": (
            "Asthma is a chronic inflammatory disease of the airways causing recurring "
            "episodes of wheezing, breathlessness, chest tightness, and coughing. Triggers "
            "cause inflammation and narrowing of the bronchial tubes, restricting airflow."
        ),
        "causes": [
            "Allergens: pollen, dust mites, pet dander, mold",
            "Air pollution and smoke exposure",
            "Respiratory infections (viruses)",
            "Cold air or weather changes",
            "Physical exercise (exercise-induced asthma)",
            "Genetic factors and family history",
        ],
        "symptoms": [
            "Recurrent wheezing sound while breathing",
            "Shortness of breath",
            "Chest tightness or pressure",
            "Persistent cough, especially at night",
            "Difficulty sleeping due to coughing",
            "Rapid breathing during attacks",
        ],
        "precautions": [
            "Identify and avoid personal asthma triggers",
            "Take controller medications as prescribed (even when feeling well)",
            "Keep rescue inhaler always accessible",
            "Use air purifiers and maintain clean indoor air",
            "Avoid smoking and secondhand smoke",
            "Get flu vaccine annually",
        ],
        "remedies": [
            "Short-acting bronchodilators (salbutamol inhaler) for acute relief",
            "Inhaled corticosteroids for long-term control",
            "Long-acting beta-agonists (LABAs) for persistent asthma",
            "Leukotriene modifiers as add-on therapy",
            "Nebulizer therapy during severe attacks",
            "Breathing exercises (pursed-lip breathing, Buteyko technique)",
        ],
        "when_to_see_doctor": "During asthma attacks not relieved by rescue inhaler – this is a medical emergency.",
        "recovery_time": "Chronic condition; attacks managed with proper treatment",
        "severity": "Moderate to Severe (varies)",
    },
}

# ─── Markov Chain for natural-sounding sentence variation ─────────────────────
def build_markov_chain(text, n=2):
    """Build an n-gram Markov chain from seed text."""
    words = text.split()
    chain = {}
    for i in range(len(words) - n):
        key = tuple(words[i:i+n])
        next_word = words[i+n]
        chain.setdefault(key, []).append(next_word)
    return chain

def markov_generate(chain, seed_words, length=20):
    """Generate a sentence using Markov chain."""
    if not chain:
        return " ".join(seed_words)
    key = tuple(seed_words[:2])
    result = list(seed_words[:2])
    for _ in range(length):
        options = chain.get(tuple(result[-2:]))
        if not options:
            break
        result.append(random.choice(options))
    sentence = " ".join(result)
    # Capitalise first letter
    return sentence[0].upper() + sentence[1:] if sentence else ""

INTRO_SEED_TEXT = """
based on your reported symptoms our advanced machine learning model has analyzed
your condition carefully after thorough analysis of the symptom pattern we have
identified the most likely diagnosis the system has processed your symptoms and
matched them against thousands of known disease profiles to provide this assessment
"""

CLOSING_SENTENCES = [
    "Please consult a qualified healthcare professional for proper diagnosis and treatment.",
    "This report is generated for informational purposes only and should not replace medical advice.",
    "Always seek guidance from a licensed physician before starting any treatment.",
    "Early diagnosis and timely treatment are key to a full and speedy recovery.",
    "Your health is your greatest asset — please take this assessment seriously.",
    "A healthcare professional can provide tests to confirm this diagnosis definitively.",
]

def generate_report(disease_name: str, confidence: float, symptoms_present: list) -> dict:
    """
    Generate a complete health report for a predicted disease.

    Parameters
    ----------
    disease_name   : str   – predicted disease label
    confidence     : float – model confidence (0–1)
    symptoms_present: list – symptoms the user checked

    Returns
    -------
    dict with all report sections
    """
    info = DISEASE_INFO.get(disease_name, {})
    if not info:
        return {"error": f"No info available for {disease_name}"}

    # Markov intro variation
    chain = build_markov_chain(INTRO_SEED_TEXT)
    seed = random.choice([
        ["based", "on"],
        ["after", "thorough"],
        ["the", "system"],
    ])
    markov_intro = markov_generate(chain, seed, length=18)

    # Format symptom list for display
    symptom_display = [s.replace("_", " ").title() for s in symptoms_present] if symptoms_present else ["Not specified"]

    report = {
        "disease_name": disease_name,
        "full_name": info.get("full_name", disease_name),
        "confidence_pct": round(confidence * 100, 1),
        "severity": info.get("severity", "Unknown"),
        "recovery_time": info.get("recovery_time", "Varies"),
        "markov_intro": markov_intro,
        "description": info.get("description", ""),
        "causes": info.get("causes", []),
        "symptoms_reported": symptom_display,
        "key_symptoms": info.get("symptoms", []),
        "precautions": info.get("precautions", []),
        "remedies": info.get("remedies", []),
        "when_to_see_doctor": info.get("when_to_see_doctor", ""),
        "closing": random.choice(CLOSING_SENTENCES),
    }
    return report
