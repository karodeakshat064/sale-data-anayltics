with open("page_1_ocr.txt", 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f if line.strip()]

for idx, line in enumerate(lines):
    print(f"{idx}: {line}")
