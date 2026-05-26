for i in range(1, 6):
    filename = f"page_{i}_ocr.txt"
    print(f"\n=================== {filename} ===================")
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        print("".join(lines[:60]))
        print(f"... and {len(lines) - 60} more lines")
