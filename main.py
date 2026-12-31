
from modules.voice_output import speak_text
import cv2
import time

from modules.object_detection import ObjectDetector
from modules.scene_description import generate_scene_description


def main():

    print("Starting Drishti-AI...")

    detector = ObjectDetector()

    # Open webcam
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not camera.isOpened():
        print("Camera not found. Trying another camera...")
        camera.release()
        camera = cv2.VideoCapture(1, cv2.CAP_DSHOW)

    if not camera.isOpened():
        print("ERROR: Cannot access webcam.")
        return

    print("Camera is running!")
    print("Click the camera window and press Q to close.")

    last_print = 0

    try:
        while True:

            success, frame = camera.read()

            if not success:
                print("Unable to capture frame.")
                break

            # YOLO object detection
            output_frame, detections = detector.detect(frame)

            # Scene description every 3 seconds
            if time.time() - last_print >= 3:

                description = generate_scene_description(detections)

                print("\nScene Description:")
                print(description)

                speak_text(description)

                last_print = time.time()

            # Display camera window
            cv2.imshow("Drishti-AI", output_frame)

            # Check Q key
            key = cv2.waitKey(1) & 0xFF

            if key == ord("q") or key == ord("Q"):
                print("Closing camera...")
                break

    except KeyboardInterrupt:
        print("Program interrupted.")

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("Camera closed successfully.")


if __name__ == "__main__":
    main()
