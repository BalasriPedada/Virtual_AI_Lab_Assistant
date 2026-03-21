import cv2
from ultralytics import YOLO
from or_guidance import ORGuidance

model = YOLO("../runs/detect/or_gate_training/weights/best.pt")
video = "../video/video2.mp4"

cap = cv2.VideoCapture(video)
guide = ORGuidance()


# distance function
def distance(box1, box2):
    x1 = int((box1[0] + box1[2]) / 2)
    y1 = int((box1[1] + box1[3]) / 2)

    x2 = int((box2[0] + box2[2]) / 2)
    y2 = int((box2[1] + box2[3]) / 2)

    return ((x1 - x2)**2 + (y1 - y2)**2) ** 0.5


while cap.isOpened():

    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)[0]

    objects = {
        "gnd_pin": [],
        "vcc_pin": [],
        "input_session": [],
        "output_session": [],
        "wires": [],
        "ic_pin": []
    }

    # Extract + draw boxes
    for box in results.boxes:
        cls = int(box.cls)
        label = model.names[cls]

        x1, y1, x2, y2 = map(int, box.xyxy[0])
        objects.setdefault(label, []).append([x1, y1, x2, y2])

        # Draw bounding box
        cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,0), 2)
        cv2.putText(frame, label, (x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

    # Detection flags
    detections = {
        "ic": False,
        "gnd_wire": False,
        "vcc_wire": False,
        "input1_wire": None,
        "input2_wire": None,
        "output_wire": False
    }

    if objects["ic_pin"]:
        detections["ic"] = True

    # Wire assignment (fixed logic)
    for i, wire in enumerate(objects["wires"]):

        min_dist = float("inf")
        assigned = None

        # GND
        for gnd in objects["gnd_pin"]:
            d = distance(wire, gnd)
            if d < min_dist:
                min_dist = d
                assigned = "gnd"

        # VCC
        for vcc in objects["vcc_pin"]:
            d = distance(wire, vcc)
            if d < min_dist:
                min_dist = d
                assigned = "vcc"

        # INPUTS
        for idx, inp in enumerate(objects["input_session"]):
            d = distance(wire, inp)
            if d < min_dist:
                min_dist = d
                assigned = f"input_{idx}"

        # OUTPUT
        for out in objects["output_session"]:
            d = distance(wire, out)
            if d < min_dist:
                min_dist = d
                assigned = "output"

        # Ignore far wires
        if min_dist > 60:
            continue

        # STEP FILTERING (CRITICAL)
        if guide.step == 2 and assigned == "gnd":
            detections["gnd_wire"] = True

        elif guide.step == 3 and assigned == "vcc":
            detections["vcc_wire"] = True

        elif guide.step == 4 and assigned == "input_0":
            detections["input1_wire"] = i

        elif guide.step == 5 and assigned == "input_1":
            detections["input2_wire"] = i

        elif guide.step == 6 and assigned == "output":
            detections["output_wire"] = True

    # Get instruction
    instruction = guide.update(detections)

    # Show instruction
    cv2.putText(frame, instruction,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2)

    # 🔥 RESIZE WINDOW (IMPORTANT FIX)
    resized_frame = cv2.resize(frame, (900, 600))  # width, height

    cv2.imshow("OR Gate Guidance", resized_frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()