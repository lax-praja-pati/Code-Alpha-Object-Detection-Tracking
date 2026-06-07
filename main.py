from ultralytics import YOLO

print("Loading model...")

model = YOLO("yolov8n.pt")

print("Starting webcam...")

model.track(
    source=0,
    show=True,
    tracker="bytetrack.yaml"
)