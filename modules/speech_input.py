"""Listen for one spoken command (needs internet)."""
import speech_recognition as sr


def listen(lang):
    """Return what was said, or an empty string."""
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as mic:
            recognizer.adjust_for_ambient_noise(mic, duration=0.3)
            audio = recognizer.listen(mic, timeout=5, phrase_time_limit=4)
        return recognizer.recognize_google(audio, language=f"{lang}-IN")
    except Exception as error:
        print("Microphone:", type(error).__name__, error)
        return ""
