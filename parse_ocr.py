import os

for i in range(1, 6):
    filename = f"page_{i}_ocr.txt"
    if not os.path.exists(filename):
        print(f"{filename} does not exist!")
        continue
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    print(f"\n=== {filename} ({len(lines)} lines) ===")
    for idx, line in enumerate(lines):
        print(f"{idx}: {line}")
