import pdfplumber

with pdfplumber.open('sales_data.pdf') as pdf:
    print("Number of pages:", len(pdf.pages))
    for i, page in enumerate(pdf.pages):
        tables = page.extract_tables()
        print(f"Page {i+1} has {len(tables)} tables")
        for j, table in enumerate(tables):
            print(f"  Table {j+1} dimensions: {len(table)}x{len(table[0]) if table else 0}")
            if table:
                print("  Headers:", table[0])
                print("  Row 1:", table[1] if len(table) > 1 else "None")
                print("  Row 2:", table[2] if len(table) > 2 else "None")
