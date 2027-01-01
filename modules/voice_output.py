
"""Text-to-Speech module for Drishti AI.
English speech works offline; Hindi and Marathi require internet.
"""

import subprocess
import sys

_process = None

ENGLISH = """
import sys
import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160)
engine.setProperty('volume', 1.0)
engine.say(sys.argv[1])
engine.runAndWait()
"""

INDIAN = """
import ctypes
import os
import sys
import tempfile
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
        return

    print("Speaking:", text, flush=True)

    code = ENGLISH if lang == "en" else INDIAN

    _process = subprocess.Popen(
        [sys.executable, "-c", code, text, lang]
    )


if __name__ == "__main__":
    speak_text("Hello! Welcome to Drishti AI.", "en")
