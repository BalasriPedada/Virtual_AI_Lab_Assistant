from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random
import base64

app = FastAPI(title="Smart Lab Assistant API")

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/")
def root():
    return {"message": "Smart Lab Assistant Backend is running"}

# Request body structure
class FrameData(BaseModel):
    image: str  # base64 image from frontend

# Correct prediction endpoint
@app.post("/predict")
def predict_experiment(data: FrameData):
    """
    Receives an image frame from frontend and returns
    a simulated (random) response.
    """

    # Decode image (for future ML use)
    image_base64 = data.image.split(",")[1]
    image_bytes = base64.b64decode(image_base64)

    # Dummy / random responses
    responses = [
        {
            "status": "correct",
            "message": "Experiment looks correct"
        },
        {
            "status": "warning",
            "message": "Possible wrong wiring detected"
        },
        {
            "status": "checking",
            "message": "Analyzing experiment..."
        }
    ]

    # Randomly pick one response
    result = random.choice(responses)

    print("Prediction sent:", result["status"])  # for verification

    return result
