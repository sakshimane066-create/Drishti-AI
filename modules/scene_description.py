
"""AI-based scene description module for Drishti-AI."""

from collections import Counter


def generate_scene_description(detections):
    """
    Generate a simple description of surroundings
    using YOLO object detection results.
    """

    if not detections:
        return "I cannot recognise any objects around you."

    # Count detected objects
    object_counts = Counter(
        item["name"] for item in detections
    )

    # Create object description
    descriptions = []

    for name, count in object_counts.items():

        if count == 1:
            descriptions.append(f"one {name}")
        else:
            descriptions.append(f"{count} {name}s")

    result = "I can see " + ", ".join(descriptions) + "."

    # Describe object positions
    positions = []

    for item in detections:
        position = item.get("position", "")

        if position and position not in positions:
            positions.append(position)

    if positions:
        result += " Objects are visible " + ", ".join(positions) + "."

    return result
