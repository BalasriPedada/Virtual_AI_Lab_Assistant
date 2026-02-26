import os
import shutil
import threading
import subprocess

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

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
VIDEO_DIR = os.path.join(PROJECT_DIR, "video")

UPLOAD_PATH = os.path.join(VIDEO_DIR, "uploaded.mp4")
STEP_FILE = os.path.join(VIDEO_DIR, "current_step.txt")

os.makedirs(VIDEO_DIR, exist_ok=True)

# ---------------- RUN POPUP ----------------
def run_guidance():
    subprocess.run([
        r"D:\4-2Project\Project\yoloenv\Scripts\python.exe",
        os.path.join(BASE_DIR, "video_guidance.py")
    ])

# ---------------- UPLOAD ----------------
@app.post("/upload-video")
async def upload_video(file: UploadFile = File(...)):

    with open(UPLOAD_PATH, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    print("Video uploaded. Starting popup guidance...")

    threading.Thread(target=run_guidance).start()

    return {"status": "running"}

# ---------------- CURRENT STEP ----------------
@app.get("/current-step")
def get_current_step():

    if os.path.exists(STEP_FILE):
        with open(STEP_FILE, "r") as f:
            return {"step": f.read()}

    return {"step": ""}