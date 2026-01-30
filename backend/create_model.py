import pickle
from sklearn.tree import DecisionTreeClassifier
import os

# Master symptom list
SYMPTOMS = [
    "fever", "cough", "headache", "fatigue", "nausea",
    "vomiting", "diarrhea", "sore throat", "shortness of breath",
    "chest pain", "dizziness", "rash", "joint pain"
]

# Example training data
# Each row corresponds to a disease and symptom vector (1 = symptom present, 0 = absent)
X = [
    # Flu: fever, cough, headache, fatigue
    [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    # Common Cold: cough, sore throat
    [0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    # Migraine: headache, nausea, dizziness
    [0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0],
    # Food Poisoning: nausea, vomiting, diarrhea
    [0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0],
    # Arthritis: joint pain, fatigue
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
]

y = ["Flu", "Common Cold", "Migraine", "Food Poisoning", "Arthritis"]

# Train the model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models')
os.makedirs(MODEL_DIR, exist_ok=True)

MODEL_PATH = os.path.join(MODEL_DIR, 'disease_model.pkl')
with open(MODEL_PATH, 'wb') as f:
    pickle.dump(model, f)

print(f"Model saved to {MODEL_PATH}")
