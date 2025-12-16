import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_animation_story(user_prompt):
    system_prompt = """
You are a professional animation story generator.

STRICT RULES:
- Return ONLY valid JSON
- No explanations
- No markdown
- No text outside JSON

JSON FORMAT:
{
  "title": "",
  "scenes": [
    {
      "scene_number": 1,
      "description": "",
      "camera": "",
      "animation_style": ""
    }
  ]
}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.7,
        max_tokens=800
    )

    raw_output = response.choices[0].message.content.strip()

    # 🔐 Safe JSON parsing
    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        return {
            "error": "Invalid JSON returned by model",
            "raw_output": raw_output
        }
