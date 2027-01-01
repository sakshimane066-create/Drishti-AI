"""Speaks text in English (offline) or Hindi/Marathi (needs internet)."""
import subprocess
import sys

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