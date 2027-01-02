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
