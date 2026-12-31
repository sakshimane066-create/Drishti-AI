"""Run: python test_detection.py   (press q in the video window to quit)"""
import time

import cv2

from modules.object_detection import ObjectDetector, summarise

detector = ObjectDetector()
camera = cv2.VideoCapture(0)
if not camera.isOpened():
    raise SystemExit("Camera not found. Close other apps using it, or try VideoCapture(1).")

last_print = 0
while True:
    ok, frame = camera.read()
    if not ok:
        print("Could not read from the camera.")
        break

    annotated, detections = detector.detect(frame)
    cv2.imshow("CodeNova - Object Detection", annotated)

    # Print every 3 seconds, not on every frame
    if time.time() - last_print > 3:
        print(summarise(detections))
        last_print = time.time()

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
