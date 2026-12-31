"""Text-to-Speech module for Drishti-AI."""

import pyttsx3

engine = pyttsx3.init()

engine.setProperty("rate", 160)
engine.setProperty("volume", 1.0)


def speak_text(text):
    """Convert the given text into spoken audio."""

    if text and text.strip():
        engine.say(text)
        engine.runAndWait()


if __name__ == "__main__":
    speak_text("Hello! Welcome to Drishti AI.")