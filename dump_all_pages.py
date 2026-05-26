for i in range(1, 6):
    filename = f"page_{i}_ocr.txt"
    print(f"\n=================== {filename} ===================")
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    for idx, line in enumerate(lines):
        print(f"{idx}: {line}")
