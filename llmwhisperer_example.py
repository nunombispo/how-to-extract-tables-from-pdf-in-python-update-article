import os
from unstract.llmwhisperer import LLMWhispererClientV2

API_KEY = os.environ.get("LLMWHISPERER_API_KEY", "<YOUR-API-KEY>")

# Initialize the V2 client
client = LLMWhispererClientV2(api_key=API_KEY)
# EU region: LLMWhispererClientV2(base_url="https://llmwhisperer-api.eu-west.unstract.com/api/v2", api_key=API_KEY)

# --- Synchronous extraction (waits for result) ---
result = client.whisper(
    file_path="apple.pdf",
    wait_for_completion=True,
    wait_timeout=200
)

extracted_text = result["extraction"]["result_text"]
print(extracted_text[:2000])

# --- Table mode with ASCII line markers (V2 feature) ---
result_table = client.whisper(
    file_path="apple.pdf",
    mode="table",                 # dedicated table processing mode
    mark_vertical_lines=True,     # draw | between columns
    mark_horizontal_lines=True,   # draw - between rows (requires mark_vertical_lines=True)
    wait_for_completion=True,
    wait_timeout=200
)

print("\n--- Table mode output ---")
print(result_table["extraction"]["result_text"][:3000])

# --- Async extraction with polling ---
async_result = client.whisper(
    file_path="best-unicef-1.pdf",
    mode="high_quality",
    output_mode="layout_preserving"
)

whisper_hash = async_result["whisper_hash"]
print(f"Job submitted. Hash: {whisper_hash}")

# Poll for status
status = client.whisper_status(whisper_hash)
print(f"Status: {status['status']}")

# Retrieve when done
if status["status"] == "processed":
    final = client.whisper_retrieve(whisper_hash)
    print(final["extraction"]["result_text"][:1000])