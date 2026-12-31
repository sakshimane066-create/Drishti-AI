# Drishti-AI – AI-Powered Accessibility Assistant

## Project Overview
Drishti-AI is an AI-powered accessibility assistant designed to help visually impaired individuals understand their surroundings using computer vision.

This project uses object detection and scene description to identify objects and provide a simple textual description of the environment.

## Technologies Used
- Python
- OpenCV
- YOLOv8
- Ultralytics
-  pyttsx3

## Current Implemented Features
- Captures live video using a webcam.
- Detects objects in the camera frame using YOLOv8.
- Identifies the approximate horizontal position of detected objects (left, centre and right).
- Generates simple natural-language scene descriptions.
- Displays detected objects with bounding boxes.
- Speaks scene descriptions aloud.

## Project Structure
- `modules/object_detection.py` – Object detection module.
- `modules/scene_description.py` – Generates descriptions from detected objects.
- `main.py` – Integrates webcam, object detection and scene description.
- `test_scene_description.py` – Tests the scene description module.

## Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Run the main application:

```bash
python main.py
```

The webcam will open and detected objects will be displayed with bounding boxes. Scene descriptions will appear in the terminal.

Press **Q** to close the application.

## Testing

Run the scene description test:

```bash
python test_scene_description.py
```

## Limitations
The current prototype identifies objects and their approximate horizontal positions. It does not measure exact distance, guarantee obstacle avoidance or provide complete environmental understanding.

## Future Scope
- Integration with smart glasses or an external camera.
- Voice-based output for scene descriptions.
- Text recognition (OCR).
- Mobile application integration.
- Improved environmental understanding.
- Voice-based output for scene descriptions

## Team Project
Drishti-AI is a collaborative project developed by the CodeNova team.
