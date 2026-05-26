import pypdfium2 as pdfium

doc = pdfium.PdfDocument("sales_data.pdf")
print("Number of pages:", len(doc))

for i, page in enumerate(doc):
    # render at 150 dpi
    bitmap = page.render(scale=2.0)
    pil_img = bitmap.to_pil()
    pil_img.save(f"page_{i+1}.png")
    print(f"Saved page_{i+1}.png")
