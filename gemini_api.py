from google import genai
import json
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key="GEMINI_API_KEY")

def extract_qas_with_gemini(text: str) -> dict:
    prompt = """
    You are an AI model that extracts structured question-answer pairs from educational material.
    Return output ONLY in valid JSON format like this:

    {
      "questions": [
        { "question": "...", "answer": "..." },
        { "question": "...", "answer": "..." }
      ]
    }

    Do not add commentary or markdown. Only extract content from the given text.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt + "\n\n" + text,
        config={
            "temperature": 0.2,
        }
    )

    output = response.text.strip()

    # Validate JSON
    try:
        return json.loads(output)
    except json.JSONDecodeError:
        print("⚠️ Invalid JSON returned. Attempting to repair...")
        fixed = attempt_json_fix(output)
        return fixed



# for fixing any mistakes made in the response given by the gemini api
def attempt_json_fix(raw_text: str) -> dict:
    
    repair_prompt = f"""
    The following text is intended to be JSON but is malformed.
    Fix it and return ONLY valid JSON.

    Text:
    {raw_text}
    """
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=repair_prompt,
        config={"temperature": 0.1}
    )
    try:
        return json.loads(response.text)
    except:
        print("❌ JSON repair failed.")
        return {}
