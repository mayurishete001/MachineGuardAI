from pydantic import BaseModel
import joblib
import pandas as pd
from typing import Literal
from app.database import engine, Base
from app import models
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import MachinePrediction
# Create FastAPI application
app = FastAPI(
    title="MachineGuard AI",
    description="Predictive Maintenance API",
    version="1.0"
)
# Create database tables
Base.metadata.create_all(bind=engine)

# Load trained ML model
model = joblib.load("models/machine_failure_model.pkl")


# Input data structure
class MachineData(BaseModel):
    machine_type: Literal["L", "M", "H"]
    air_temperature: float
    process_temperature: float
    rotational_speed: int
    torque: float
    tool_wear: int


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to MachineGuard AI API"
    }


# Prediction API

@app.post("/predict")
def predict(
    data: MachineData,
    db: Session = Depends(get_db)
):

    input_data = pd.DataFrame([{
        "Type": data.machine_type,
        "Air temperature [K]": data.air_temperature,
        "Process temperature [K]": data.process_temperature,
        "Rotational speed [rpm]": data.rotational_speed,
        "Torque [Nm]": data.torque,
        "Tool wear [min]": data.tool_wear
    }])

    prediction = int(model.predict(input_data)[0])

    if prediction == 1:
        result = "Machine Failure"
    else:
        result = "Normal"

    # Save prediction in database
    new_prediction = MachinePrediction(
        machine_type=data.machine_type,
        air_temperature=data.air_temperature,
        process_temperature=data.process_temperature,
        rotational_speed=data.rotational_speed,
        torque=data.torque,
        tool_wear=data.tool_wear,
        prediction=prediction,
        status=result
    )

    db.add(new_prediction)
    db.commit()
    db.refresh(new_prediction)

    return {
        "id": new_prediction.id,
        "prediction": prediction,
        "status": result,
        "message": "Prediction saved successfully!"
    }
@app.get("/predictions")
def get_predictions(db: Session = Depends(get_db)):
    records = db.query(MachinePrediction).order_by(
        MachinePrediction.id.desc()
    ).all()

    return records
@app.get("/predictions/{prediction_id}")
def get_prediction(prediction_id: int, db: Session = Depends(get_db)):
    record = db.query(MachinePrediction).filter(
        MachinePrediction.id == prediction_id
    ).first()

    if record is None:
        return {"message": "Prediction not found"}

    return record