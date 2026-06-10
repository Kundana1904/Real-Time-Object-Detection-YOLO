import cv2
for i in range(5):
    cap=cv2.VideoCapture(i)
    print(f"Checking camera {i}:{cap.isOpened()}")
    cap.release()