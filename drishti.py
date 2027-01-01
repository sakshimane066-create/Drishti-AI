"""Drishti-AI with English, Hindi and Marathi. Run: python drishti.py"""
import subprocess
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import cv2

from modules.object_detection import ObjectDetector
from modules.scene_description import generate_scene_description

# English name: (Hindi, Marathi)
NAMES = {
    "person": ("व्यक्ति", "व्यक्ती"), "bottle": ("बोतल", "बाटली"),
    "cup": ("कप", "कप"), "chair": ("कुर्सी", "खुर्ची"),
    "book": ("किताब", "पुस्तक"), "cell phone": ("मोबाइल फ़ोन", "मोबाईल फोन"),
    "laptop": ("लैपटॉप", "लॅपटॉप"), "remote": ("रिमोट", "रिमोट"),
    "backpack": ("बैग", "बॅग"), "handbag": ("हैंडबैग", "हँडबॅग"),
    "keyboard": ("कीबोर्ड", "कीबोर्ड"), "mouse": ("माउस", "माउस"),
    "tv": ("टीवी", "टीव्ही"), "dining table": ("मेज़", "टेबल"),
    "bed": ("बिस्तर", "पलंग"), "couch": ("सोफ़ा", "सोफा"),
    "clock": ("घड़ी", "घड्याळ"), "spoon": ("चम्मच", "चमचा"),
    "car": ("कार", "कार"), "dog": ("कुत्ता", "कुत्रा"), "cat": ("बिल्ली", "मांजर"),
}
PLACES = {
    "on the left": ("बाईं ओर", "डावीकडे"),
    "in the centre": ("बीच में", "मध्यभागी"),
    "on the right": ("दाईं ओर", "उजवीकडे"),
}


def describe(detections, lang):
    """lang is 'hi' (Hindi) or 'mr' (Marathi)."""
    i = 0 if lang == "hi" else 1
    if not detections:
        return ("मुझे कोई वस्तु पहचान में नहीं आ रही है।",
                "मला कोणतीही वस्तू ओळखता येत नाही.")[i]
    counts = Counter((d["name"], d["position"]) for d in detections)
    other = ("अन्य वस्तु", "इतर वस्तू")[i]
    parts = [f"{PLACES[place][i]} {n} {NAMES[name][i] if name in NAMES else other}"
             for (name, place), n in counts.items()]
    return ", ".join(parts) + (" है।", " आहे.")[i]


_process = None

ENGLISH = """
import sys, pyttsx3
e = pyttsx3.init()
e.setProperty('rate', 160)
e.say(sys.argv[1])
e.runAndWait()
"""

INDIAN = """
import ctypes, os, sys, tempfile
from gtts import gTTS
path = os.path.join(tempfile.gettempdir(), 'drishti_speech.mp3')
gTTS(sys.argv[1], lang=sys.argv[2]).save(path)
play = ctypes.windll.winmm.mciSendStringW
play(f'open "{path}" type mpegvideo alias s', None, 0, None)
play('play s wait', None, 0, None)
play('close s', None, 0, None)
"""


def speak_text(text, lang="en"):
    global _process
    if not text or not text.strip():
        return
    if _process and _process.poll() is None:
        return  # still speaking the previous sentence
    print("Speaking:", text, flush=True)
    code = ENGLISH if lang == "en" else INDIAN
    _process = subprocess.Popen([sys.executable, "-c", code, text, lang])


def load_reader(lang):
    """Load the text reader. Returns None if it cannot start."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        # Windows may block the "bidi" library; English, Hindi and
        # Marathi are left-to-right, so a stand-in is enough.
        try:
            import bidi.wrapper
        except ImportError:
            import types
            sys.modules["bidi"] = types.SimpleNamespace(get_display=lambda t, *a, **k: t)
        import easyocr
        print("Loading text reader, please wait...")
        return easyocr.Reader(["en"] if lang == "en" else [lang, "en"], gpu=False)
    except Exception as error:
        print("Text reading is not available:", error)
        return None


def read_text(reader, frame):
    return " ".join(reader.readtext(frame, detail=0, paragraph=True))


def stop_speaking():
    if _process is not None and _process.poll() is None:
        _process.kill()
        _process.wait()


def ask_language():
    """Ask aloud for a language. Typing is the backup."""
    codes = {"english": "en", "hindi": "hi", "marathi": "mr"}
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        for attempt in range(3):
            speak_text("Say English, Hindi, or Marathi.")
            _process.wait()  # do not record our own voice
            with sr.Microphone() as mic:
                recognizer.adjust_for_ambient_noise(mic, duration=0.5)
                print("Listening...")
                try:
                    audio = recognizer.listen(mic, timeout=5, phrase_time_limit=3)
                    heard = recognizer.recognize_google(audio, language="en-IN").lower()
                except (sr.WaitTimeoutError, sr.UnknownValueError):
                    continue
            print("You said:", heard)
            for word, code in codes.items():
                if word in heard:
                    return code
    except Exception as error:
        print("Voice selection is not available:", error)
    choice = input("Type 1 = English, 2 = Hindi, 3 = Marathi, then press Enter: ")
    return {"2": "hi", "3": "mr"}.get(choice.strip(), "en")


def main():
    lang = ask_language()

    detector = ObjectDetector()
    reader = load_reader(lang)
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not camera.isOpened():
        print("Cannot open the camera.")
        return
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)  # sharper picture for text
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    print("Click the camera window.  R = read text,  S = stop voice,  Q = quit")

    pool = ThreadPoolExecutor(max_workers=1)  # reads without freezing the video
    job = None
    last = 0
    while True:
        ok, frame = camera.read()
        if not ok:
            break
        shown, detections = detector.detect(frame)

        if job is not None and job.done():
            try:
                text = job.result()
            except Exception as error:
                print("Reading failed:", error)
                text = ""
            job = None
            stop_speaking()
            nothing = {"en": "I could not find any text.",
                       "hi": "मुझे कोई लिखा हुआ नहीं मिला।",
                       "mr": "मला कोणताही मजकूर सापडला नाही."}
            speak_text(text or nothing[lang], lang)

        busy = _process is not None and _process.poll() is None
        if job is None and not busy and time.time() - last >= 3:
            if lang == "en":
                speak_text(generate_scene_description(detections), lang)
            else:
                speak_text(describe(detections, lang), lang)
            last = time.time()

        cv2.imshow("Drishti-AI", shown)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("r") and reader is not None and job is None:
            stop_speaking()
            print("Reading text, hold the page still...")
            job = pool.submit(read_text, reader, frame.copy())
        elif key == ord("s"):
            stop_speaking()
            last = time.time() + 5
        elif key == ord("q"):
            break

    stop_speaking()
    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()