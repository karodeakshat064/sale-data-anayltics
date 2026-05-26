import os

search_paths = [
    r"C:\Program Files\Tesseract-OCR\tesseract.exe",
    r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    r"C:\Users\Lenovo\AppData\Local\Tesseract-OCR\tesseract.exe",
    r"C:\Users\Lenovo\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
]

found = False
for path in search_paths:
    if os.path.exists(path):
        print(f"Tesseract found at: {path}")
        found = True

if not found:
    print("Tesseract was not found in common paths.")
