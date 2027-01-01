
import sys
import cv2

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QLabel,
    QPushButton, QVBoxLayout, QHBoxLayout, QWidget
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap

from camera import Camera


class DrishtiWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Drishti AI - Accessibility Assistant")
        self.setGeometry(200, 100, 1000, 650)

        self.camera = Camera()

        # Main layout
        main_layout = QVBoxLayout()

        # Heading
        heading = QLabel("DRISHTI AI")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet(
            "font-size: 30px; font-weight: bold; color: #2563eb;"
        )

        subtitle = QLabel("AI-Powered Accessibility Assistant")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Camera preview
        self.camera_label = QLabel("Camera is currently OFF")
        self.camera_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.camera_label.setMinimumSize(640, 360)
        self.camera_label.setStyleSheet(
            "background-color: #202020; color: white; "
            "font-size: 18px; border: 2px solid #555;"
        )

        # Status
        self.status_label = QLabel("Status: Camera stopped")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Buttons
        self.start_button = QPushButton("Start Camera")
        self.stop_button = QPushButton("Stop Camera")
        self.capture_button = QPushButton("Capture Image")

        self.stop_button.setEnabled(False)
        self.capture_button.setEnabled(False)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)
        button_layout.addWidget(self.capture_button)

        # Add widgets
        main_layout.addWidget(heading)
        main_layout.addWidget(subtitle)
        main_layout.addWidget(self.camera_label)
        main_layout.addWidget(self.status_label)
        main_layout.addLayout(button_layout)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

        # Timer for camera frames
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)

        # Button connections
        self.start_button.clicked.connect(self.start_camera)
        self.stop_button.clicked.connect(self.stop_camera)
        self.capture_button.clicked.connect(self.capture_image)

    def start_camera(self):
        if self.camera.start():
            self.timer.start(30)
            self.status_label.setText("Status: Camera running")
            self.start_button.setEnabled(False)
            self.stop_button.setEnabled(True)
            self.capture_button.setEnabled(True)
        else:
            self.status_label.setText("Status: Could not access camera")

    def update_frame(self):
        frame = self.camera.get_frame()

        if frame is not None:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            height, width, channels = rgb_frame.shape
            image = QImage(
                rgb_frame.data, width, height,
                channels * width, QImage.Format.Format_RGB888
            )

            pixmap = QPixmap.fromImage(image)
            self.camera_label.setPixmap(
                pixmap.scaled(
                    self.camera_label.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

    def stop_camera(self):
        self.timer.stop()
        self.camera.stop()

        self.camera_label.clear()
        self.camera_label.setText("Camera is currently OFF")
        self.status_label.setText("Status: Camera stopped")

        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.capture_button.setEnabled(False)

    def capture_image(self):
        frame = self.camera.get_frame()

        if frame is not None:
            from datetime import datetime
            import os

            folder = os.path.join(
                os.path.dirname(__file__), "captures"
            )
            os.makedirs(folder, exist_ok=True)

            filename = datetime.now().strftime(
                "capture_%Y%m%d_%H%M%S.jpg"
            )
            filepath = os.path.join(folder, filename)

            cv2.imwrite(filepath, frame)
            self.status_label.setText(
                f"Image saved: {filename}"
            )

    def closeEvent(self, event):
        self.timer.stop()
        self.camera.stop()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = DrishtiWindow()
    window.show()

    sys.exit(app.exec())
