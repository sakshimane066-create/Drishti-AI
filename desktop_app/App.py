"""Drishti-AI: camera + object detection + text reading + voice.
Run from the project folder:  python desktop_app/app.py
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))  # so Python finds the modules in the project folder
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import cv2
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QKeySequence, QPixmap, QShortcut
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QPushButton,
                               QVBoxLayout, QWidget)

from camera import Camera
from modules.object_detection import ObjectDetector, summarise

# Windows may block a file in the "bidi" library. EasyOCR needs that library
# only for right-to-left scripts, so English reading works with this stand-in.
try:
    import bidi.wrapper
except ImportError:
    import types
    sys.modules["bidi"] = types.SimpleNamespace(get_display=lambda text, *a, **k: text)

from ocr_module import extract_text


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Drishti AI - Accessibility Assistant")
        self.resize(900, 700)

        self.camera = Camera()
        self.detector = ObjectDetector()
        self.detect_pool = ThreadPoolExecutor(max_workers=1)
        self.ocr_pool = ThreadPoolExecutor(max_workers=1)
        self.detect_job = None
        self.ocr_job = None
        self.voice = None
        self.frame = None
        self.detections = None

        self.video = QLabel("Camera is OFF")
        self.video.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video.setMinimumSize(640, 420)
        self.video.setStyleSheet("background:#202020; color:white; font-size:18px;")
        self.output = QLabel("Press Start Camera")
        self.output.setWordWrap(True)
        self.output.setStyleSheet("font-size:20px;")

        buttons = QHBoxLayout()
        for label, key, action in [
            ("Start Camera (S)", "S", self.start),
            ("Stop Camera (X)", "X", self.stop),
            ("Describe (D)", "D", self.describe),
            ("Read Text (R)", "R", self.read),
        ]:
            button = QPushButton(label)
            button.setMinimumHeight(60)
            button.clicked.connect(action)
            QShortcut(QKeySequence(key), self).activated.connect(action)
            buttons.addWidget(button)

        layout = QVBoxLayout(self)
        layout.addWidget(self.video, stretch=1)
        layout.addWidget(self.output)
        layout.addLayout(buttons)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_frame)

    def say(self, text):
        self.output.setText(text)
        if self.voice and self.voice.poll() is None:
            self.voice.kill()  # stop the previous sentence
        # A separate process keeps the video moving while it speaks
        code = "import sys; from speech_module import speak_text; speak_text(sys.argv[1])"
        self.voice = subprocess.Popen([sys.executable, "-c", code, text], cwd=ROOT)

    def start(self):
        if self.timer.isActive():
            return
        if self.camera.start():
            self.timer.start(30)
            self.output.setText("Camera running. Press D to describe or R to read text.")
        else:
            self.say("I could not open the camera.")

    def stop(self):
        self.timer.stop()
        self.camera.stop()
        self.frame = self.detections = None
        self.video.setText("Camera is OFF")

    def update_frame(self):
        frame = self.camera.get_frame()
        if frame is None:
            return
        self.frame = frame

        shown = frame
        if self.detect_job is None:
            self.detect_job = self.detect_pool.submit(self.detector.detect, frame.copy())
        elif self.detect_job.done():
            shown, self.detections = self.detect_job.result()
            self.detect_job = None
            self.show_frame(shown)
        if self.detections is None:
            self.show_frame(shown)

        if self.ocr_job and self.ocr_job.done():
            job, self.ocr_job = self.ocr_job, None
            self.say(job.result() or "I could not find any readable text.")

    def show_frame(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, _ = rgb.shape
        image = QImage(rgb.data, w, h, 3 * w, QImage.Format.Format_RGB888)
        self.video.setPixmap(QPixmap.fromImage(image).scaled(
            self.video.size(), Qt.AspectRatioMode.KeepAspectRatio))

    def describe(self):
        if self.detections is None:
            self.say("Please start the camera and wait a moment.")
        else:
            self.say(summarise(self.detections))

    def read(self):
        if self.frame is None:
            self.say("Please start the camera first.")
        elif self.ocr_job is None:
            self.say("Reading. Please hold still.")
            self.ocr_job = self.ocr_pool.submit(extract_text, self.frame.copy())

    def closeEvent(self, event):
        self.stop()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec())