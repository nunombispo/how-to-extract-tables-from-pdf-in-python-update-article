import tabula
import pandas as pd

# --- Basic extraction: all pages ---
dfs = tabula.read_pdf(
    "best-unicef-1.pdf",
    pages="all",
    multiple_tables=True   # return each detected table as a separate DataFrame
)

print(f"Tables detected: {len(dfs)}")
for i, df in enumerate(dfs):
    print(f"\n--- Table {i + 1} ({df.shape[0]} rows x {df.shape[1]} cols) ---")
    print(df.head())