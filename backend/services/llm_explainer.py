def explain_prediction(disease):
    explanations = {
        "Flu": "Flu is usually caused by influenza virus and symptoms include fever, fatigue, and cough.",
        "Common Cold": "Common Cold is a mild viral infection causing sneezing and cough.",
        "Migraine": "Migraine causes severe headaches, nausea, and sensitivity to light."
    }
    return explanations.get(disease, "No explanation available.")
