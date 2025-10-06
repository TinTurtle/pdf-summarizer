from fastapi import FastAPI, UploadFile, File
from text_extractors import extract_from_doc, extract_from_pdf
import os
import re
import json 

STORAGE_DIR = "stored_qas"
os.makedirs(STORAGE_DIR, exist_ok=True)


async def upload(file: UploadFile):
    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as f:
        f.write(await file.read())

    if file.filename.endswith(".pdf"):
        text = extract_from_pdf(file_path)
    elif file.filename.endswith(".docx"):
        text = extract_from_doc(file_path)
    else:
        os.remove(file_path)
        return {"error": "Unsupported file type"}

    os.remove(file_path)
    
    qas = split_questions(text)

    save_path = os.path.join(STORAGE_DIR, f"{file.filename}.json")
    with open(save_path, "w", encoding="utf-8") as f:
        json.dump(qas, f, indent=4, ensure_ascii=False)

    return qas

