
import pyttsx3

# Initialize Text-to-Speech engine
engine = pyttsx3.init()

# Set speech properties
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)


def speak_text(text):

    if not text or not text.strip():
        print("No text available to read.")
        return

    print("Speaking:", text)

    engine.say(text)
    engine.runAndWait()


# Test the speech module
if __name__ == "__main__":

    sample_text = "Welcome to Drishti AI. Text recognition is working successfully."

    speak_text(sample_text)
