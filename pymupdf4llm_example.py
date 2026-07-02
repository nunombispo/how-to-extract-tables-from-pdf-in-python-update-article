import pymupdf4llm
import json

# --- Basic extraction to Markdown ---
md_text = pymupdf4llm.to_markdown("best-unicef-1.pdf")
print(md_text[:2000])   # preview first 2000 chars

# --- JSON output: cell-level table data with bounding boxes ---
json_str = pymupdf4llm.to_json("best-unicef-1.pdf")
data = json.loads(json_str)

for page_num, page in enumerate(data.get("pages", [])):
    for block in page.get("boxes", []):
        if block["boxclass"] == "table":
            print(f"\nPage {page_num + 1} — Table found:")
            for row in block["table"]["cells"][:3]:
                print("  ", row)

# --- TXT output for plain downstream processing ---
txt = pymupdf4llm.to_text("best-unicef-1.pdf")
print(txt[:1000])