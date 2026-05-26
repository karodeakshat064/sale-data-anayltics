import pdfplumber

with pdfplumber.open('sales_data.pdf') as pdf:
    for i, page in enumerate(pdf.pages):
        text = page.extract_text()
        print(f"--- Page {i+1} ---")
        if text:
            print(text[:500])
            print("Length of text:", len(text))
        else:
            print("No text found.")
