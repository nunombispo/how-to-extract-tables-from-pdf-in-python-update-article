# How to Extract Tables from PDFs in Python

Companion code for benchmarking **8 Python libraries** for PDF table extraction: open-source coordinate parsers, layout/OCR tools, and AI-powered options.

Each script runs against the same two test documents so you can compare setup, output format, and extraction quality side by side.

## Test documents

| File | Description |
|---|---|
| `apple.pdf` | Apple Inc. annual financial statements — dense, multi-column tables with cosmetic borders |
| `best-unicef-1.pdf` | UNICEF annual report — mixed layouts, nested headers, some borderless sections |

## Requirements

- Python 3.10+
- A virtual environment (recommended)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

Install dependencies per library before running its example. There is no single `requirements.txt` because each tool has different system dependencies and optional extras.

Run any example from the repo root:

```bash
python pypdf_example.py
python pdfplumber_example.py
```

## Library notes

### pypdf

Not a table extractor — included to show what raw text extraction looks like and how to crop pages before passing them to a specialist tool.

### Camelot

- `flavor="lattice"` — bordered tables with actual PDF line objects
- `flavor="stream"` — borderless tables via whitespace clustering

Lattice mode returns zero tables on `apple.pdf` because that document uses cosmetic borders, not PDF line objects.

### Tabula

Spawns a Java subprocess on each call. Verify Java is available:

```bash
java -version
```

### unstructured

The example uses `strategy="hi_res"` with `infer_table_structure=True` for table HTML output. The `fast` strategy is quicker but misses most table structure.

### Surya

The heaviest setup in this repo. On first run, model weights are downloaded and a VLM backend starts (`vllm` or `llama.cpp`).

For CPU inference, place a `llama-server` binary in `bin/` or install via Homebrew:

```bash
brew install llama.cpp
```

`marker-pdf` is commented out in the script because it currently pins an older `surya-ocr` version. See the script header for details.

### LLMWhisperer

Set your API key before running:

```bash
export LLMWHISPERER_API_KEY="your-key-here"
python llmwhisperer_example.py
```

Sign up at [unstract.com/llmwhisperer](https://unstract.com/llmwhisperer). The example demonstrates default extraction, `table` mode with ASCII line markers, and the async polling pattern.

## Quick picks

| Use case | Start here |
|---|---|
| DataFrames / CSV from digital PDFs | `pdfplumber_example.py` |
| LLM-ready Markdown, zero config | `pymupdf4llm_example.py` |
| Scanned PDFs, fully local open source | `surya_example.py` |
| Scanned PDFs, cloud API, LLM pipelines | `llmwhisperer_example.py` |
| PDF manipulation only (no tables) | `pypdf_example.py` |
