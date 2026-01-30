import pickle
import os

# Load the model
MODEL_PATH = os.path.join(os.path.dirname(__file__), '../models/disease_model.pkl')
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

# Master symptom list (expandable)
# backend/services/predictor.py

# List of all possible symptoms
SYMPTOMS = [
    "fever", "cough", "headache", "fatigue", "nausea", 
    "vomiting", "diarrhea", "sore throat", "shortness of breath",
    "chest pain", "dizziness", "rash", "joint pain"
]

# Mapping of diseases to their symptoms
DISEASES = {
    "Flu": ["fever", "cough", "fatigue", "headache", "sore throat"],
    "Common Cold": ["cough", "sore throat", "headache", "fatigue"],
    "Food Poisoning": ["nausea", "vomiting", "diarrhea", "fatigue"],
    "Migraine": ["headache", "nausea", "dizziness"],
    "Allergy": ["rash", "sore throat", "cough", "sneezing"],
    "Heart Issue": ["chest pain", "shortness of breath", "dizziness", "fatigue"],
    "Joint Disease": ["joint pain", "fatigue", "swelling"]
}

# Function to predict disease based on selected symptoms
def predict_disease(symptoms):
    max_score = 0
    best_disease = "Unknown"
    for disease, disease_symptoms in DISEASES.items():
        score = len(set(symptoms) & set(disease_symptoms))
        if score > max_score:
            max_score = score
            best_disease = disease
    if max_score == 0:
        return "Unknown"
    return best_disease
