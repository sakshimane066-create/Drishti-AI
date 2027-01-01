"""Object detection for Drishti-AI using YOLOE-26 (Member 1: Sakshi)."""
from collections import Counter

from ultralytics import YOLO, YOLOE

# What to look for. Add or remove names here.
CLASSES = ["person", "tree", "stairs", "bag", "car", "motorcycle", "bicycle",
           "bus", "truck", "auto rickshaw", "dog", "cow", "pole", "pothole",
           "wall", "chair", "table", "bench", "bottle", "cup", "book",
           "cell phone", "laptop"]

PLURALS = {"person": "people", "bus": "buses", "bench": "benches", "stairs": "stairs"}


class ObjectDetector:
    def __init__(self, model_path="yoloe-26s-seg.pt", min_confidence=0.3):
        try:
            self.model = YOLOE(model_path)
            self.model.set_classes(CLASSES)
        except Exception as error:
            print("Advanced model failed:", error)
            print("Using yolov8s instead. It cannot find trees or stairs.")
            self.model = YOLO("yolov8s.pt")
        self.min_confidence = min_confidence

    def detect(self, frame):
        """Return (frame with boxes, list of detections)."""
        result = self.model.predict(frame, conf=self.min_confidence,
                                    imgsz=480, verbose=False)[0]
        width = frame.shape[1]
        detections = []
        for box in result.boxes:
            x1, _, x2, _ = box.xyxy[0].tolist()
            centre = (x1 + x2) / 2
            if centre < width / 3:
                position = "on the left"
            elif centre > 2 * width / 3:
                position = "on the right"
            else:
                position = "in the centre"
            detections.append({"name": result.names[int(box.cls[0])],
                               "confidence": float(box.conf[0]),
                               "position": position})
        return result.plot(masks=False), detections


def summarise(detections):
    """Turn detections into one English sentence."""
    if not detections:
        return "I do not recognise any objects."
    counts = Counter((d["name"], d["position"]) for d in detections)
    parts = [f"{n} {name if n == 1 else PLURALS.get(name, name + 's')} {place}"
             for (name, place), n in counts.items()]
    return "I can see " + ", ".join(parts) + "."