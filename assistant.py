"""Drishti-AI assistant.  V = voice command, R = read, S = stop, Q = quit."""
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import cv2

from modules import language_manager as lm
from modules.object_detection import ObjectDetector
from modules.speaker import Speaker

# Things worth a warning when they are straight ahead
HAZARDS = {"person", "car", "bus", "truck", "motorcycle", "bicycle",
           "dog", "cow", "auto rickshaw", "tree", "pole", "stairs", "pothole", "wall"}
SIDES = {"left": "on the left", "right": "on the right", "centre": "in the centre"}


def read_text(frame):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:  # Windows may block "bidi"; English reading works without it
        import bidi.wrapper
    except ImportError:
        import types
        sys.modules["bidi"] = types.SimpleNamespace(get_display=lambda t, *a, **k: t)
    from ocr_module import extract_text  # Sanika's module, loaded on first use
    return extract_text(frame)


def hear(lang):
    from modules.speech_input import listen
    return listen(lang)


def main():
    lang = {"2": "hi", "3": "mr"}.get(input("1 English  2 Hindi  3 Marathi: ").strip(), "en")
    detector, speaker = ObjectDetector(), Speaker()
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not camera.isOpened():
        sys.exit("Cannot open the camera.")
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)  # sharper picture for text
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    pool = ThreadPoolExecutor(max_workers=2)
    asked, last_scan, last_text = False, time.time(), ""
    ocr_job = voice_job = None
    spoken, previous, steady = None, None, 0
    print("Click the camera window. V = voice, R = read, S = stop, Q = quit")

    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("Camera stopped.")
                break
            shown, found = detector.detect(frame)
            key = cv2.waitKey(1) & 0xFF
            command = {ord("r"): "read", ord("s"): "stop"}.get(key)
            if key == ord("q"):
                break
            if key == ord("v") and voice_job is None:
                speaker.stop()
                print("Listening...")
                voice_job = pool.submit(hear, lang)
            if voice_job and voice_job.done():
                heard, voice_job = voice_job.result(), None
                print("Heard:", heard)
                command = lm.parse_command(heard) or "unknown"

            if command in lm.LANGS:
                lang = command
                speaker.say(lm.say("lang", lang), lang)
            elif command == "stop":
                speaker.stop()
            elif command == "repeat" and speaker.last:
                speaker.say(speaker.last, lang)
            elif command == "read" and ocr_job is None:
                speaker.stop()
                print("Reading, hold still...")
                ocr_job, asked = pool.submit(read_text, frame.copy()), True
            elif command == "all":
                speaker.say(lm.describe(found, lang), lang)
            elif command in SIDES:
                side = [d for d in found if d["position"] == SIDES[command]]
                speaker.say(lm.describe(side, lang), lang)
            elif command == "unknown":
                speaker.say(lm.say("unknown", lang), lang)

            if ocr_job and ocr_job.done():
                try:
                    text = ocr_job.result()
                except Exception as error:
                    print("Reading failed:", error)
                    text = ""
                ocr_job = None
                new = len(text) >= 3 and text.lower() != last_text.lower()
                if asked:
                    speaker.say(text or lm.say("notext", lang), lang)
                elif new and not speaker.busy():
                    speaker.say(text, lang)
                last_text, last_scan = text or last_text, time.time()

            # Announce only a NEW scene that stayed the same for 5 frames
            scene = sorted((d["name"], d["position"]) for d in found)
            steady = steady + 1 if scene == previous else 0
            previous = scene
            quiet = not (speaker.busy() or ocr_job or voice_job)
            if quiet and steady >= 5 and scene != spoken and scene:
                ahead = [d["name"] for d in found
                         if d["position"] == "in the centre" and d["name"] in HAZARDS]
                message = lm.describe(found, lang)
                if ahead:
                    warning = lm.say("warn", lang, lm.name_of(ahead[0], lang),
                                     lm.PLACES["in the centre"][lm.LANGS[lang]])
                    message = warning + " " + message
                speaker.say(message, lang)
                spoken = scene

            # Look for text on whatever is shown, every 6 seconds
            if quiet and ocr_job is None and time.time() - last_scan >= 6:
                ocr_job, asked = pool.submit(read_text, frame.copy()), False

            status = f"{lang.upper()}  {'LISTENING' if voice_job else 'READING' if ocr_job else 'READY'}"
            cv2.putText(shown, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            cv2.imshow("Drishti-AI", shown)
    finally:
        speaker.stop()
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()