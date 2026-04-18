from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Load the trained model and label encoders
model = joblib.load("cyber_risk_model.pkl")
encoders = joblib.load("encoders.pkl")

app = FastAPI(title="Cyber Risk Prediction API")


# Define the expected request body
class AttackInput(BaseModel):
    attack_type: str
    industry: str
    risk_score: float
    response_time_min: int
    data_compromised_GB: float


@app.get("/")
def home():
    return {"message": "Cyber Risk Prediction API is running"}


@app.post("/predict",
    summary= "Predict cyber attack severity",
    description= "Returns the expected severity level based on attack type, industry, risk score, response time and compromised data size.")
def predict(data: AttackInput):

    # Convert text fields into the same encoded format used during training
    input_data = pd.DataFrame([{
        "attack_type": data.attack_type,
        "industry": data.industry,
        "risk_score": data.risk_score,
        "response_time_min": data.response_time_min,
        "data_compromised_GB": data.data_compromised_GB
    }])

    try:
        input_data["attack_type"] = encoders["attack_type"].transform(input_data["attack_type"])
        input_data["industry"] = encoders["industry"].transform(input_data["industry"])
    except ValueError:
        return {"error": "Invalid attack_type or industry value"}

    # Run the prediction
    prediction = model.predict(input_data)[0]

    # Map the predicted value back to its original severity label
    severity_labels = dict(
        zip(
            encoders["severity_level"].transform(encoders["severity_level"].classes_),
            encoders["severity_level"].classes_
        )
    )

    return {
        "predicted_severity": severity_labels[prediction]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)