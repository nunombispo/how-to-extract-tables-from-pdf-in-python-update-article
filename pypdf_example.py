from pypdf import PdfReader

reader = PdfReader("apple.pdf")

print(f"Pages: {len(reader.pages)}")
print(f"Title: {reader.metadata.title}")

# --- Basic text extraction ---
print("\n--- Basic text extraction ---")
for i, page in enumerate(reader.pages):
    text = page.extract_text()
    print(f"\n--- Page {i + 1} ---")
    print(text[:500])

# --- Attempting layout-aware text extraction ---
# extract_text() accepts a visitor function for finer control
def visitor(text, cm, tm, font_dict, font_size):
    # tm = text matrix: [a, b, c, d, x, y]
    x, y = tm[4], tm[5]
    if text.strip():
        print(f"  [{x:.0f}, {y:.0f}] '{text}'")

page = reader.pages[0]
print("\n--- Layout-aware text extraction ---")
page.extract_text(visitor_text=visitor)

# --- Using pypdf to pre-process before a table extractor ---
# Crop a page region and save as a new single-page PDF,
# then pass THAT to pdfplumber or Camelot for table extraction.
from pypdf import PdfWriter

writer = PdfWriter()
page = reader.pages[0]

# Crop to the bottom half (where the table lives)
page.mediabox.top = page.mediabox.top / 2
writer.add_page(page)

with open("cropped_page.pdf", "wb") as f:
    writer.write(f)

print("Saved: cropped_page.pdf (ready for table extractor)")