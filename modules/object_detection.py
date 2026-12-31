"""Object detection for CodeNova (Member 1: Sakshi)."""
from collections import Counter

from ultralytics import YOLO

PLURALS = {"person": "people", "knife": "knives", "bench": "benches",
           "couch": "couches", "bus": "buses", "wine glass": "wine glasses",
           "sandwich": "sandwiches", "toothbrush": "toothbrushes",
           "mouse": "mice", "sheep": "sheep", "skis": "skis",
           "scissors": "scissors"}


class ObjectDetector:
    def __init__(self, model_path="yolov8n.pt", min_confidence=0.5):
        # The model file downloads automatically the first time
        self.model = YOLO(model_path)
        self.min_confidence = min_confidence

    def detect(self, frame):
        """Take an OpenCV frame. Return (frame with boxes, list of detections)."""
        result = self.model(frame, conf=self.min_confidence, verbose=False)[0]
        width = frame.shape[1]
        detections = []
        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            centre = (x1 + x2) / 2
            if centre < width / 3:
                position = "on the left"
            elif centre > 2 * width / 3:
                position = "on the right"
            else:
                position = "in the centre"
            detections.append({
                "name": result.names[int(box.cls[0])],
                "confidence": float(box.conf[0]),
                "position": position,
            })
        return result.plot(), detections


def summarise(detections):
    """Turn detections into one sentence for the voice module."""
    if not detections:
        return "I do not recognise any objects."
    counts = Counter((d["name"], d["position"]) for d in detections)
    parts = []
    for (name, position), n in counts.items():
        word = name if n == 1 else PLURALS.get(name, name + "s")
        parts.append(f"{n} {word} {position}")
    return "I can see " + ", ".join(parts) + "."
