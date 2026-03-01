import os
import cv2
import numpy as np
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
import exper_guidance as guidance

app = FastAPI()

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- PATHS ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))

MODEL_PATH = os.path.join(
    PROJECT_DIR,
    "runs",
    "detect",
    "train",
    "weights",
    "best.pt"
)

print("Loading YOLO model...")
model = YOLO(MODEL_PATH)
print("Model Loaded Successfully")

# ---------------- RESET STATE ----------------
def reset_state():
    guidance.state = {
        "ic_done": False,
        "vcc_done": False,
        "gnd_done": False,
        "input_done": False,
        "output_done": False
    }

    guidance.confirm_counter = {
        "vcc": 0,
        "gnd": 0,
        "input": 0,
        "output": 0
    }

reset_state()

# ---------------- PROCESS FRAME ----------------
@app.post("/process-frame")
async def process_frame(file: UploadFile = File(...)):

    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    results = model(frame, conf=0.25)  # slightly higher conf for speed

    detections = {
        "ic": [],
        "wire": [],
        "pin_vcc": [],
        "pin_gnd": [],
        "input_section": [],
        "output_section": [],
        "led": []
    }

    boxes_to_send = []

    for box in results[0].boxes:
        cls = int(box.cls[0])
        name = model.names[cls]
        conf = float(box.conf[0])
        x1, y1, x2, y2 = box.xyxy[0].tolist()

        if name in detections:
            detections[name].append([x1, y1, x2, y2])

        boxes_to_send.append({
            "label": name,
            "confidence": round(conf, 2),
            "x1": x1,
            "y1": y1,
            "x2": x2,
            "y2": y2
        })

    message = guidance.generate_guidance(detections)

    return {
        "guidance": message,
        "boxes": boxes_to_send
    }


@app.get("/reset")
def reset():
    reset_state()
    return {"status": "reset done"}