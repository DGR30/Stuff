from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="ML Inference Service")
model = joblib.load("model.joblib")

class PredictionInput(BaseModel):
    features: list[float]

@app.get("/")
def home():
    return {"message": "API is online"}

@app.post("/predict")
def predict(data: PredictionInput):
    prediction = model.predict([data.features])
    return {"prediction": int(prediction[0])}