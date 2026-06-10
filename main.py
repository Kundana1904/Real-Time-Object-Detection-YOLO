import cv2
from ultralytics import YOLO
model=YOLO("yolov8n.pt")
results=model("sample_images/test.jpg")
results[0].show()
results[0].save(filename="outputs/result.jpg")
print("Detection completed!")

