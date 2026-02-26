from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.train(
    data="D:/4-2Project/Project/dataset/data.yaml",
    epochs=20,
    imgsz=640,
    batch=2,
    device="cpu",
    workers=0,
    cache=False
)
