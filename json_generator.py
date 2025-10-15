from text_extractors import extract_from_doc, extract_from_pdf
import os
import re
import json 
from gemini_api import extract_qas_with_gemini 

INPUT_DIR = "raw-files"
OUTPUT_DIR = "json-files"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def process_files():
    for filename in os.listdir(INPUT_DIR):
        file_path = os.path.join(INPUT_DIR, filename)
        print(f"📘 Processing: {filename}")

        if filename.endswith(".pdf"):
            text = extract_from_pdf(file_path)
        elif filename.endswith(".docx"):
            text = extract_from_doc(file_path)
        else:
            print(f"⚠️ Unsupported file type: {filename}")
            continue

        # Call Gemini for structuring
        json_output = extract_qas_with_gemini(text)

        # Save JSON response
        save_path = os.path.join(OUTPUT_DIR, f"{os.path.splitext(filename)[0]}.json")
        with open(save_path, "w", encoding="utf-8") as f:
            json.dump(json_output, f, indent=4, ensure_ascii=False)

        print(f"✅ Saved structured data → {save_path}\n")



