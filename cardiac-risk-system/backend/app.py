from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import numpy as np
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],   # allow POST, OPTIONS, etc.
    allow_headers=["*"],
)

model = joblib.load("cardiac_model.pkl")

class PatientData(BaseModel):
    age: int = Field(..., ge=1, le=120, description="Age in years (1-120)")
    max_heart_rate: int = Field(..., ge=40, le=250, description="Maximum heart rate achieved in bpm")
    systolic_bp: int = Field(..., ge=50, le=300, description="Resting systolic blood pressure in mm Hg")
    cholesterol: int = Field(..., ge=50, le=700, description="Serum cholesterol in mg/dl")
    fasting_sugar: int = Field(..., ge=0, le=1, description="Fasting blood sugar > 120 mg/dl (0 = False, 1 = True)")
    exercise_angina: int = Field(..., ge=0, le=1, description="Exercise induced angina (0 = No, 1 = Yes)")
    height: float = Field(..., gt=30, le=250, description="Height in cm")
    weight: float = Field(..., gt=2, le=500, description="Weight in kg")

@app.post("/assess")
def assess(data: PatientData):
    bmi = data.weight / ((data.height / 100) ** 2)

    X = np.array([[
        data.age,
        data.max_heart_rate,
        data.systolic_bp,
        data.cholesterol,
        data.fasting_sugar,
        data.exercise_angina
    ]])
    prob = model.predict_proba(X)[0][1]
    if prob < 0.3:
        risk = "Low"
        advice = "Maintain healthy lifestyle and regular checkups."
    elif prob < 0.6:
        risk = "Moderate"
        advice = "Monitor vitals, improve diet, and increase physical activity."
    else:
        risk = "High"
        advice = "Consult a cardiologist for further evaluation."

    return {
        "bmi": round(bmi, 2),
        "risk_probability": round(prob * 100, 1),
        "risk_level": risk,
        "advice": advice
    }
