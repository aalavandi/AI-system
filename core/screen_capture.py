# core/screen_capture.py
import pytesseract
from PIL import Image
import io

def capture_screen_from_file(file_bytes):
    """
    Accepts uploaded image bytes and returns extracted text using OCR
    """
    image = Image.open(io.BytesIO(file_bytes))
    text = pytesseract.image_to_string(image)
    return text
