# Drishti-AI – AI-Powered Accessibility Assistant

## Project Overview

Drishti-AI is an AI-powered accessibility assistant designed to help visually impaired individuals understand their surroundings using computer vision and text recognition.

The system uses object detection, scene description and Optical Character Recognition (OCR) to identify objects, describe the surrounding environment and read visible text. The detected information is converted into speech to provide audio assistance to the user.

## Technologies Used

- Python
- OpenCV
- YOLOv8
- Ultralytics
- EasyOCR
- pyttsx3
- NumPy

## Current Implemented Features

- Captures live video using a webcam.
- Detects objects in camera frames using YOLOv8.
- Identifies the approximate horizontal position of detected objects (left, centre and right).
- Generates simple natural-language descriptions of the surrounding environment.
- Displays detected objects with bounding boxes.
- Recognizes and extracts English text from images using EasyOCR.
- Converts extracted text into speech.
- Provides audio output for scene descriptions.

## Project Structure

```text
Drishti-AI/
│
├── modules/
│   ├── object_detection.py
│   ├── scene_description.py
│   └── voice_output.py
│
├── main.py
├── ocr_module.py
├── speech_module.py
├── test_scene_description.py
├── test_ocr_speech.py
├── sample.jpg
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/sakshimane066-create/Drishti-AI.git
cd Drishti-AI
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Run the main application:

```bash
python main.py
```

The webcam will open, and detected objects will be displayed with bounding boxes. Scene descriptions will be generated and provided through the application's output.

Press **Q** to close the application.

## OCR and Text-to-Speech

The OCR module uses EasyOCR to recognize and extract text from images.

The extracted text is passed to the speech module, which uses pyttsx3 to convert the recognized text into audio.

To test OCR and text-to-speech functionality:

```bash
python test_ocr_speech.py
```

## Testing

Run the scene description test:

```bash
python test_scene_description.py
```

Run the OCR and speech test:

```bash
python test_ocr_speech.py
```

## Planned Hardware Integration

To make Drishti-AI more portable and accessible, the team plans to integrate smart glasses equipped with a camera.

The proposed hardware setup will include:

- **Camera-enabled smart glasses:** Capture the user's surroundings.
- **Android smartphone:** Act as a communication bridge between the smart glasses and the Python-based application.
- **Python AI system:** Process the received camera frames using object detection, scene description and OCR.
- **Audio output:** Provide spoken descriptions and recognized text to the user through a connected audio device.

### Proposed Hardware Workflow

1. The smart glasses camera captures the surrounding environment.
2. The captured video or frames are transmitted to a compatible Android smartphone.
3. The smartphone forwards the camera data to the Drishti-AI processing system.
4. The Python application processes the frames using its AI modules.
5. Detected objects, scene descriptions and recognized text are converted into speech.
6. Audio feedback is provided to the user.

**Note:** Smart glasses and Android smartphone integration is planned and is not yet implemented in the current prototype. Actual integration will depend on the selected glasses, SDK availability and live camera-streaming support.

## Limitations

- The current prototype uses a webcam for capturing live video.
- Object detection identifies objects and their approximate horizontal positions.
- The system does not measure exact distances or guarantee obstacle avoidance.
- Scene descriptions may not capture every detail of the environment.
- OCR accuracy depends on image quality, lighting and text visibility.
- Smart glasses and mobile application integration are not yet implemented.

## Future Scope

- Integration with camera-enabled smart glasses.
- Android smartphone connectivity for live camera streaming.
- Multilingual text recognition and audio output.
- Voice-based interaction and commands.
- Improved environmental and scene understanding.
- Mobile application development.
- Improved real-time performance and accessibility features.

## Team Project

Drishti-AI is a collaborative project developed by the **CodeNova Team**.
