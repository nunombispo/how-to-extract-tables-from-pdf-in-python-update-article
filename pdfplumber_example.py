import pdfplumber
import csv

PDF_PATH = "best-unicef-1.pdf"

with pdfplumber.open(PDF_PATH) as pdf:
    print(f"Total pages: {len(pdf.pages)}")

    all_tables = []

    for page_num, page in enumerate(pdf.pages, start=1):
        # Default extraction
        tables = page.extract_tables()

        if not tables:
            print(f"  Page {page_num}: no tables detected")
            continue

        print(f"  Page {page_num}: {len(tables)} table(s)")
        for table in tables:
            all_tables.append(table)
            for row in table[:3]:   # preview first 3 rows
                print("  ", row)

# --- Advanced: custom table settings ---
from pdfplumber.utils import DEFAULT_X_TOLERANCE, DEFAULT_Y_TOLERANCE

custom_settings = {
    "vertical_strategy": "lines",       # or "text" for borderless tables
    "horizontal_strategy": "lines",
    "snap_tolerance": 3,
    "join_tolerance": 3,
    "edge_min_length": 3,
    "min_words_vertical": 1,
    "min_words_horizontal": 1,
    "text_tolerance": 3,
}

with pdfplumber.open(PDF_PATH) as pdf:
    page = pdf.pages[0]
    table = page.extract_table(table_settings=custom_settings)
    print("\nCustom extraction (first table, first 5 rows):")
    if table:
        for row in table[:5]:
            print(row)

# --- Region-based extraction: target a specific area of the page ---
with pdfplumber.open(PDF_PATH) as pdf:
    page = pdf.pages[0]
    # Crop to bottom half of the page (where financial data often lives)
    cropped = page.crop((0, page.height / 2, page.width, page.height))
    table = cropped.extract_table()
    if table:
        print("\nRegion-based extraction:")
        for row in table[:5]:
            print(row)