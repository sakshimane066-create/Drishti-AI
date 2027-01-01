
import cv2


class Camera:

    def __init__(self):
        self.capture = None

    def start(self):
        self.capture = cv2.VideoCapture(0)

        if not self.capture.isOpened():
            print("Error: Could not access webcam.")
            self.capture.release()
            self.capture = None
            return False

        return True

    def get_frame(self):
        if self.capture is not None:
            success, frame = self.capture.read()

            if success:
                return frame

        return None

    def stop(self):
        if self.capture is not None:
            self.capture.release()
            self.capture = None
