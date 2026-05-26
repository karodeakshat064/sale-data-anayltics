import pypdfium2 as pdfium

doc = pdfium.PdfDocument("sales_data.pdf")
page = doc[1] # Page 2
bitmap = page.render(scale=4.0) # Render at double resolution
pil_img = bitmap.to_pil()
pil_img.save("page_2_clear.png")
print("Saved page_2_clear.png")
