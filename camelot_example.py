import camelot
import pandas as pd

# --- Lattice mode: bordered tables ---
tables = camelot.read_pdf(
    "apple.pdf",
    pages="all",
    flavor="lattice"   # default; best for tables with visible borders
)

print(f"Tables found: {len(tables)}")

for i, table in enumerate(tables):
    print(f"\n--- Table {i + 1} ---")
    print(f"Parsing accuracy: {table.parsing_report['accuracy']:.1f}%")
    print(table.df.head())

# --- Stream mode: borderless tables ---
tables_stream = camelot.read_pdf(
    "apple.pdf",
    pages="1",
    flavor="stream",
    edge_tol=500       # tolerance for column edge alignment
)

print(f"\nStream mode tables: {len(tables_stream)}")
print(tables_stream[0].df)