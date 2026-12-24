import os

from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
from fastapi.middleware.cors import CORSMiddleware

# Explicit CORS allow-lists per environment. Wildcard origins are never used.
DEV_ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
PROD_ALLOWED_ORIGINS = [
    "https://cardiac-risk-assessment.vercel.app",
]
ALLOWED_METHODS = ["GET", "POST", "OPTIONS"]
ALLOWED_HEADERS = ["Content-Type", "Accept"]


def get_allowed_origins() -> list[str]:
    """Return the CORS allow-list for the current environment.

    ``production`` uses ``PROD_ALLOWED_ORIGINS`` and ``development`` (the default)
    uses ``DEV_ALLOWED_ORIGINS``. Setting the comma-separated
    ``CORS_ALLOWED_ORIGINS`` environment variable overrides either default.
    Wildcard entries are dropped so a misconfiguration cannot re-enable open CORS.
    """
    configured = os.getenv("CORS_ALLOWED_ORIGINS")
    if configured:
        origins = [
            origin.strip().rstrip("/")
            for origin in configured.split(",")
            if origin.strip()
        ]
        return [origin for origin in origins if origin != "*"]

    if os.getenv("APP_ENV", "development").lower() == "production":
        return list(PROD_ALLOWED_ORIGINS)
    return list(DEV_ALLOWED_ORIGINS)


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),
    allow_credentials=True,
    allow_methods=ALLOWED_METHODS,
    allow_headers=ALLOWED_HEADERS,
)
model = joblib.load("cardiac_model.pkl")
class PatientData(BaseModel):
    age: int
    max_heart_rate: int      # thalch
    systolic_bp: int         # trestbps
    cholesterol: int         # chol
    fasting_sugar: int       # fbs (0 or 1)
    exercise_angina: int     # exang (0 or 1)
    height: float
    weight: float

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
