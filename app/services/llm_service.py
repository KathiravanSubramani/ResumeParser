import os
import json
import re
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")


def extract_resume_data(resume_text: str) -> dict:
    """
    Sends resume text to LLM and returns structured JSON.
    Includes safety handling for markdown-wrapped responses.
    """

    prompt = f"""
    Extract structured resume data from the following text.

    Return ONLY raw valid JSON.
    Do NOT use markdown.
    Do NOT wrap in ```json.
    Do NOT include explanations.

    Use this exact format:

    {{
        "contact": {{
            "name": "",
            "email": "",
            "phone": "",
            "location": ""
        }},
        "summary": "",
        "work_experience": [
            {{
                "company": "",
                "role": "",
                "duration": "",
                "responsibilities": []
            }}
        ],
        "education": [
            {{
                "degree": "",
                "institution": "",
                "year": ""
            }}
        ],
        "skills": [],
        "certifications": []
    }}

    Resume Text:
    {resume_text}
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a resume parsing assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("LLM returned empty response")

    content = content.strip()

    print("RAW LLM RESPONSE:", content)

    # Remove markdown code blocks if present
    if content.startswith("```"):
        content = re.sub(r"```json", "", content)
        content = re.sub(r"```", "", content)
        content = content.strip()

    try:
        parsed_json = json.loads(content)
        return parsed_json

    except json.JSONDecodeError:
        print("Invalid JSON from LLM:", content)
        raise ValueError("LLM did not return valid JSON")