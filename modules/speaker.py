"""Speech in a separate process, so the camera never freezes."""
import subprocess
import sys

OFFLINE = "import sys,pyttsx3; e=pyttsx3.init(); e.say(sys.argv[1]); e.runAndWait()"
ONLINE = """
import ctypes, os, sys, tempfile
from gtts import gTTS
path = os.path.join(tempfile.gettempdir(), f'drishti_{os.getpid()}.mp3')
gTTS(sys.argv[1], lang=sys.argv[2]).save(path)
mci = ctypes.windll.winmm.mciSendStringW
mci(f'open "{path}" type mpegvideo alias s', None, 0, None)
mci('play s wait', None, 0, None)
mci('close s', None, 0, None)
os.remove(path)
"""


class Speaker:
    def __init__(self):
        self.process = None
        self.last = ""

    def busy(self):
        return self.process is not None and self.process.poll() is None

    def stop(self):
        if self.busy():
            self.process.kill()
            self.process.wait()

    def say(self, text, lang):
        self.stop()  # never overlap two voices
        self.last = text
        print("Speaking:", text)
        code = OFFLINE if lang == "en" else ONLINE
        self.process = subprocess.Popen([sys.executable, "-c", code, text, lang])
