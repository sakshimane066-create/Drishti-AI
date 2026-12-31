
import easyocr
import cv2

# Initialize EasyOCR
print("Loading OCR model...")

reader = easyocr.Reader(['en'], gpu=False)

print("OCR model loaded successfully!")


def extract_text(image):
    """
    Extract text from an image using EasyOCR.
    Accepts an OpenCV image frame.
    """

    if image is None:
        print("Invalid image!")
        return ""

    # Perform OCR
    results = reader.readtext(image)

    extracted_text = []

    for detection in results:
        text = detection[1]
        confidence = detection[2]

        if confidence >= 0.40:
            extracted_text.append(text)

            print(f"Detected: {text}")
            print(f"Confidence: {confidence:.2f}")

    return " ".join(extracted_text)


# Test independently using a sample image
if __name__ == "__main__":

    image = cv2.imread("sample.jpg")

    if image is None:
        print("Sample image not found!")
    else:
        result = extract_text(image)

        print("\nFinal Extracted Text:")
        print(result)
