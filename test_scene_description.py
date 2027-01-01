
from modules.scene_description import generate_scene_description

detections = [
    {"name": "person", "confidence": 0.92,
     "position": "on the left"},

    {"name": "chair", "confidence": 0.87,
     "position": "in the centre"},

    {"name": "chair", "confidence": 0.89,
     "position": "on the right"}
]

description = generate_scene_description(detections)

print("Scene Description:")
print(description)
