import requests
import json

def call_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3:8b",
            "prompt": prompt,
            "stream": False,
            "temperature": 0
        }
    )
    return response.json()["response"]


def generate_lesson(subject, topic, total_seconds):

    words_per_minute = 170
    total_minutes = total_seconds / 60
    # 🔥 Dynamic scene count and categories
    if total_minutes <= 1.0:
        num_sections = 2
        section_guidelines = "Exactly 2 sections: Introduction, Core Concepts"
    elif total_minutes <= 1.5:
        num_sections = 3
        section_guidelines = "Exactly 3 sections: Introduction, Core Concepts, Mechanism"
    elif total_minutes <= 2.2:
        num_sections = 4
        section_guidelines = "Exactly 4 sections: Introduction, Core Concepts, Examples, Summary"
    elif total_minutes <= 3.2:
        num_sections = 5
        section_guidelines = "Exactly 5 sections: Introduction, Background, Mechanism, Examples, Summary"
    else:
        num_sections = 7
        section_guidelines = "Exactly 7 sections: Introduction, History, Principles, Mechanics, Applications, Case Studies, Recap"

    prompt = f"""
You are a professional teacher.

Explain the topic '{topic}' in the subject '{subject}' strictly in **English**.
Ensure the content is unique, insightful, and specifically tailored to this topic (avoid generic filler).

Structure the lesson into {num_sections} sections as follows:
{section_guidelines}

GRAMMAR & STYLE RULES:
1. STRICT PLURALIZATION: Use 'objects', 'forces', 'planets' (no apostrophe) for plural forms. 
2. APOSTROPHES: Use 's ONLY for possessives (e.g., "Newton's Laws") or contractions (e.g., "It's a process").
3. DO NOT use "object's" when you mean the plural "objects".
4. Use professional, academic, yet engaging English.

For EACH section, provide:
1. A relevant category name as the heading (Maximum 3 words).
2. EXACTLY 4 concise bullet points.
3. Each bullet point MUST be:
    - A proper, complete sentence (no fragments).
    - DO NOT use math symbols, fractions, or decimals.
    - Maximum 12 words and strictly one single line.
    - Ends with a full stop.

Format the output strictly as a JSON object:
{{
  "title": "{topic}",
  "sections": [
    {{
      "heading": "Introduction",
      "bullets": ["Bullet 1.", "Bullet 2.", "Bullet 3.", "Bullet 4."]
    }},
    ... (total {num_sections} sections)
  ]
}}

No preamble, no extra text, ONLY the JSON.
"""

    lesson = None
    for attempt in range(3):
        try:
            response_text = call_ollama(prompt)
            json_str = response_text.strip()
            if "```json" in json_str:
                json_str = json_str.split("```json")[1].split("```")[0].strip()
            elif "```" in json_str:
                json_str = json_str.split("```")[1].split("```")[0].strip()
            
            lesson = json.loads(json_str)
            if "sections" in lesson and len(lesson["sections"]) >= 4:
                break
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")

    if not lesson:
        # Fallback
        lesson = {
            "title": topic,
            "sections": [
                {"heading": "Introduction", "bullets": ["Error generating content.", "Please try again.", "Checking connection.", "Internal error."]}
            ]
        }

    return lesson