import cv2
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r"D:\ocr_1\tesseract.exe"

# OCR config
custom_config = r'--oem 3 --psm 6'

# Load image
img = cv2.imread("test.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# METHOD 1
_, thresh1 = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

# METHOD 2
thresh2 = cv2.adaptiveThreshold(gray, 255,
                                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                cv2.THRESH_BINARY, 11, 2)

# METHOD 3
blur = cv2.GaussianBlur(gray, (5,5), 0)
_, thresh3 = cv2.threshold(blur, 150, 255, cv2.THRESH_BINARY)

# OCR
text1 = pytesseract.image_to_string(thresh1, config=custom_config)
text2 = pytesseract.image_to_string(thresh2, config=custom_config)
text3 = pytesseract.image_to_string(thresh3, config=custom_config)

results = [text1, text2, text3]

# 🔥 AUTO SELECT BEST TEXT
def score_text(text):
    words = text.split()
    valid_words = [w for w in words if re.match(r'^[A-Za-z]{3,}$', w)]
    return len(valid_words)

best_text = max(results, key=score_text)

# 🧹 CLEANING FUNCTION
def clean_text(text):
    text = re.sub(r'[^A-Za-z0-9\s.,]', ' ', text)
    text = text.upper()
    text = re.sub(r'\s+', ' ', text)

    # 🔥 Fix common OCR mistakes
    text = text.replace("0", "O")
    text = text.replace("1", "I")
    text = text.replace("LOGEM", "LOREM")
    text = text.replace("KUSQUAM", "NUSQUAM")

    return text.strip()

# 🧾 FORMAT FUNCTION
def format_text(text):
    sentences = text.split('.')
    formatted = '.\n'.join(s.strip() for s in sentences if s.strip())
    return formatted

# FINAL OUTPUT
final_text = clean_text(best_text)
final_text = format_text(final_text)

print("\n🔥 FINAL FORMATTED TEXT:\n")
print(final_text)