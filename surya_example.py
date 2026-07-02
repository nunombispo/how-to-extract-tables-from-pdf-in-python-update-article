# surya-ocr 0.20.0 (Surya 2) — table recognition example
# Requires: pip install surya-ocr==0.20.0
# Runtime backend: vllm (NVIDIA GPU) or llama.cpp (CPU / Apple Silicon)
# Note: marker-pdf 1.10.2 pins surya-ocr<0.18; Option B requires surya 0.17.x
#       until https://github.com/datalab-to/marker/issues/1048 is resolved.

import os

# Point surya to the local llama-server binary (CPU build).
# On macOS/Linux with brew:  brew install llama.cpp  (sets it on PATH automatically)
# Pre-built Linux binary used here: bin/llama-server  (from ggml-org/llama.cpp releases)
BIN_DIR = os.path.join(os.path.dirname(__file__), "bin")
os.environ["LLAMA_CPP_BINARY"] = os.path.join(BIN_DIR, "llama-server")
os.environ["LD_LIBRARY_PATH"] = BIN_DIR + ":" + os.environ.get("LD_LIBRARY_PATH", "")

# ── Option A: Surya directly (table recognition from images) ──────────────
import pypdfium2
from PIL import Image
from surya.inference import SuryaInferenceManager
from surya.table_rec import TableRecPredictor

# Render the first page of a PDF to a PIL Image (scale=2 → ~144 dpi)
doc = pypdfium2.PdfDocument("apple.pdf")
page = doc[0]
image = page.render(scale=2).to_pil()
doc.close()

# SuryaInferenceManager auto-detects and starts the appropriate backend
# (vllm for NVIDIA GPU, llama.cpp for CPU / Apple Silicon)
manager = SuryaInferenceManager()
predictor = TableRecPredictor(manager)

# Simple mode: returns row/column bounding boxes only
results = predictor([image], mode="simple")

result = results[0]
print(f"Rows detected: {len(result.rows)}")
print(f"Cols detected: {len(result.cols)}")
for row in result.rows:
    conf = f"{row.confidence:.2f}" if row.confidence is not None else "N/A"
    print(f"  Row {row.row_id}: polygon={row.polygon}, confidence={conf}")

# Full mode: returns complete <table> HTML with colspan/rowspan
results_full = predictor([image], mode="full")
result_full = results_full[0]
print("\nFull HTML table:")
print(result_full.html[:500])

# Cell-level data (available in both modes)
for cell in result_full.cells[:5]:
    print(f"  Cell row={cell.row_id} col={cell.col_id}: polygon={cell.polygon}")


# ── Option B: Marker TableConverter (requires surya-ocr<0.18 / marker-pdf 1.10.2) ──
# marker-pdf 1.10.2 is not yet compatible with surya-ocr 0.20.
# To use TableConverter, pin surya-ocr to 0.17.x:
#   pip install "surya-ocr==0.17.1" marker-pdf
#
# from marker.converters.table import TableConverter
# from marker.models import create_model_dict
# from marker.output import text_from_rendered
#
# models = create_model_dict()
# converter = TableConverter(artifact_dict=models)
# rendered = converter("best-unicef-1.pdf")
# text, metadata, images = text_from_rendered(rendered)
# print(text[:3000])
