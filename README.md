# Drishti-AI – AI-Powered Accessibility Assistant

Drishti-AI helps visually impaired people understand their surroundings. It watches a live webcam, identifies objects and tells the user what is there and on which side.

## Features
- Live object detection with bounding boxes (YOLOE-26)
- Position of each object: left, centre or right
- Spoken descriptions in English, Hindi and Marathi
- Cautions for people and vehicles straight ahead
- English text reading from the camera (EasyOCR)
- Voice commands, such as "What is on my left?" and "Read this text"

## What it looks for
Person, tree, stairs, bag, car, motorcycle, bicycle, bus, truck, auto rickshaw, dog, cow, pole, pothole, wall, chair, table, bench, bottle, cup, book, mobile phone and laptop. Detection quality varies with the object and lighting.

## Technology
Python, OpenCV, Ultralytics YOLOE-26, EasyOCR, pyttsx3, gTTS, SpeechRecognition, PyAudio, NumPy

## Setup (Windows)
```
git clone https://github.com/sakshimane066-create/Drishti-AI.git
cd Drishti-AI
python -m venv venv
venv\Scripts\activate
pip install ultralytics opencv-python easyocr pyttsx3 gTTS SpeechRecognition PyAudio numpy
pip uninstall -y opencv-python opencv-python-headless
pip install opencv-python
python assistant.py
```
The first run needs internet to download the models. Hindi and Marathi speech and voice commands always need internet.

## Controls
Click the camera window, then press **V** (voice command), **R** (read text), **S** (stop speaking) or **Q** (quit).

## Hardware Integration (Planned)
The current prototype uses a laptop webcam. The glasses will act as the eyes and ears, while a connected computer or phone does the processing.

```mermaid
flowchart LR
    C[Camera on glasses] -->|USB or Wi-Fi| P[Laptop, later Android phone]
    D[Distance sensor] --> M[Microcontroller]
    M -->|Wi-Fi| P
    M --> V[Vibration alert]
    P --> A[Open-ear or bone conduction earphones]
    B[Microphone and button] --> P
```

| Stage | Hardware | Processing | Goal |
|---|---|---|---|
| 1 | USB webcam clipped to glasses, earphones | Laptop in a backpack | Test the idea while walking with a sighted helper |
| 2 | XIAO ESP32S3 Sense (camera, Wi-Fi), battery | Laptop or PC on the same network | Make the glasses wireless |
| 3 | Glasses camera, VL53L1X distance sensor, vibration motor, button | Android phone | Portable device |

### Real-time processing
1. The camera sends frames to the processing device.
2. Only the newest frame is processed, so alerts do not lag behind.
3. YOLOE finds objects and their side (left, centre, right).
4. The distance sensor checks for close obstacles straight ahead and triggers vibration without waiting for the camera model.
5. Speech is limited to new or important changes. Text is read mainly on request.

### Software changes needed
- Make the camera source configurable (USB camera number or Wi-Fi stream address).
- Read frames in a separate thread and keep only the latest one.
- For Android, write a mobile app, export the model to a mobile format such as TFLite, and replace the Windows-only audio playback.

### Challenges to test
Battery life, heat, weight on the frame, Wi-Fi delay, low light, motion blur and sensor range in bright sunlight.

## Limitations
- It does not measure distance or speed, or guarantee obstacle avoidance.
- It can miss or misidentify objects, including stairs and potholes.
- It is not a replacement for a white cane.

## Future Scope
With more time and funding, we plan to add:
- Camera-enabled smart glasses connected to an Android phone
- Distance measurement with a depth sensor
- Estimating the speed of approaching vehicles
- A model trained on Indian road hazards
- GPS navigation, SOS alerts and currency recognition
- Text reading in Hindi and Marathi

Funding would go towards a camera, sensors, a test phone, data collection and testing with visually impaired users.

## Team CodeNova
Sakshi Mane, Anushka Kadam, Sanika Chavan and Srushti Patil
