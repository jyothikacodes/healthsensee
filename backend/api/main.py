from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services.predictor import predict_disease, SYMPTOMS
from services.llm_explainer import explain_prediction

app = FastAPI()

# Allow frontend to access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class SymptomsRequest(BaseModel):
    symptoms: list[str]

@app.get("/")
def root():
    return {"message": "HealthSense backend is running!"}

@app.get("/symptoms")
def get_symptoms():
    return {"symptoms": SYMPTOMS}

@app.post("/predict")
def predict(request: SymptomsRequest):
    disease = predict_disease(request.symptoms)
    explanation = explain_prediction(disease)
    return {"disease": disease, "explanation": explanation}
