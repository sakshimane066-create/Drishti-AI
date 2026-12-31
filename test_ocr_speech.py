
import cv2

from ocr_module import extract_text
from speech_module import speak_text

# Load sample image
image = cv2.imread("sample.jpg")

if image is None:
    print("Image not found!")
else:
    print("Reading image...")

    # Extract text using OCR
    extracted_text = extract_text(image)

    # Convert extracted text into speech
    if extracted_text:
        print("\nReading extracted text aloud...")
        speak_text(extracted_text)
    else:
        print("No readable text found.")
