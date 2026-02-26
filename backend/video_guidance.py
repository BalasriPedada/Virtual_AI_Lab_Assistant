import os
import cv2
import time
from ultralytics import YOLO
import guidance

print("Starting popup guidance...")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))
VIDEO_DIR = os.path.join(PROJECT_DIR, "video")

input_path = os.path.join(VIDEO_DIR, "uploaded.mp4")
step_file = os.path.join(VIDEO_DIR, "current_step.txt")

model = YOLO(os.path.join(PROJECT_DIR, "runs", "detect", "train", "weights", "best.pt"))

cap = cv2.VideoCapture(input_path)

# -------- RESET STATE --------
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

cv2.namedWindow("NOT Gate Guidance", cv2.WINDOW_NORMAL)
cv2.resizeWindow("NOT Gate Guidance", 1000, 700)

def draw_guidance(img, text):
    h, w, _ = img.shape

    overlay = img.copy()
    cv2.rectangle(overlay, (0, 0), (w, 80), (0, 0, 0), -1)
    img = cv2.addWeighted(overlay, 0.6, img, 0.4, 0)

    cv2.putText(img, text, (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (0, 0, 255), 3, cv2.LINE_AA)

    return img

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, conf=0.15)

    detections = {
        "ic": [],
        "wire": [],
        "pin_vcc": [],
        "pin_gnd": [],
        "input_section": [],
        "output_section": [],
        "led": []
    }

    for box in results[0].boxes:
        conf = float(box.conf[0])
        cls = int(box.cls[0])
        name = model.names[cls]
        x1, y1, x2, y2 = box.xyxy[0].tolist()

        if name == "wire" and conf < 0.35:
            continue
        if name in ["pin_vcc", "pin_gnd", "ic"] and conf < 0.40:
            continue
        if name in ["input_section", "output_section"] and conf < 0.15:
            continue

        if name in detections:
            detections[name].append([x1, y1, x2, y2])

    message = guidance.generate_guidance(detections)

    # write step for frontend
    with open(step_file, "w") as f:
        f.write(message)

    annotated = results[0].plot()
    annotated = draw_guidance(annotated, message)

    cv2.imshow("NOT Gate Guidance", annotated)

    time.sleep(0.03)

    if cv2.waitKey(25) == 27:
        break

cap.release()
cv2.destroyAllWindows()
print("Finished")