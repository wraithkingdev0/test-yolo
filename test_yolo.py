from ultralytics import YOLO

model = YOLO("yolov8n.pt")   # downloads automatically if missing

# image
results = model("https://ultralytics.com/images/bus.jpg")
results[0].show()            # opens a window with detections
