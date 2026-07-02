from unstructured.partition.pdf import partition_pdf
from unstructured.documents.elements import Table
import csv

# --- Basic extraction (fast strategy, text layer only) ---
elements = partition_pdf("best-unicef-1.pdf")

print(f"Elements extracted: {len(elements)}")
for el in elements[:5]:
    print(type(el).__name__, ":", str(el)[:120])

# --- Table extraction (hi_res strategy) ---
elements_hires = partition_pdf(
    "best-unicef-1.pdf",
    strategy="hi_res",
    infer_table_structure=True,   # returns HTML in table.metadata.text_as_html
)

tables = [el for el in elements_hires if isinstance(el, Table)]
print(f"\nTables found: {len(tables)}")

for i, table in enumerate(tables):
    print(f"\n--- Table {i + 1} ---")
    print(f"Text preview: {str(table)[:200]}")
    print(f"HTML (first 400 chars): {table.metadata.text_as_html[:400]}")