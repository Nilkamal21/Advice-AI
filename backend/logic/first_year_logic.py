from ai.cohere_engine import career_mentor
import json
import re

def analyze_first_year(data):
    domain_status = data.get("domain_status")          # "Decided" or "Not yet decided"
    chosen_domain = data.get("chosen_domain")
    coding_experience = data.get("coding_experience")  # Yes / No
    coding_languages = data.get("coding_languages", [])
    learning_style = data.get("learning_style")
    interest_questions = data.get("interest_questions", {})

    # ==============================
    # CASE 1: DOMAIN ALREADY DECIDED
    # ==============================
    if domain_status == "Decided" and chosen_domain:
        prompt = f"""
You are a calm and encouraging mentor for a first-year college student.

Student details:
Chosen domain: {chosen_domain}
Coding experience: {coding_experience}
Languages used before: {coding_languages}
Preferred learning style: {learning_style}

Respond ONLY in valid JSON.
Do NOT use markdown.

JSON format (ORDER MATTERS):
{{
  "message": "Reassure the student that first year is for exploration, not pressure.",

  "how_to_start_from_zero": [
    "Explain clearly how to begin learning this domain from scratch."
  ],

  "beginner_projects": [
    "2 very simple beginner-friendly project ideas related to the chosen domain."
  ],

  "learning_resources": {{
    "beginner": [
      "Free YouTube resources suitable for absolute beginners."
    ]
  }},

  "important_note": "State clearly that GitHub, LinkedIn, internships, and placements are NOT required in first year."
}}

Rules:
- Keep tone relaxed and motivating
- No placement or internship talk
- No paid resources
- Language must be very simple
"""

    # ==============================
    # CASE 2: STUDENT IS CONFUSED
    # ==============================
    else:
        prompt = f"""
You are a friendly mentor helping a confused first-year student explore interests.

Student details:
Coding experience: {coding_experience}
Languages used before: {coding_languages}
Learning style: {learning_style}
Interest responses: {interest_questions}

Respond ONLY in valid JSON.
Do NOT use markdown.
Do NOT suggest any project ideas.

JSON format (ORDER MATTERS):
{{
  "message": "Reassure the student that confusion is completely normal in first year.",

  "suggested_domains": [
    "2 or 3 suitable domains based on interest responses."
  ],

  "why_these_domains": [
    "Explain clearly why these domains match the student's interests and learning style."
  ],

  "how_to_explore_next": [
    "Explain how the student should explore these domains step by step without pressure."
  ],

  "learning_resources": {{
    "exploration": [
      "Free YouTube resources to explore domains at a high level."
    ]
  }},

  "important_note": "Clearly state that no decision, projects, GitHub, or placements are required right now."
}}

Rules:
- Do NOT suggest projects
- No placement or internship talk
- No aptitude or coding tests
- Keep language very simple and reassuring
"""

    # ==============================
    # AI CALL + SAFE JSON PARSING
    # ==============================
    ai_output = career_mentor(prompt)
    parsed_result = ai_output

    try:
        cleaned_output = re.sub(r"```json|```", "", ai_output).strip()
        parsed_result = json.loads(cleaned_output)
    except Exception:
        print("⚠️ First-year JSON parsing failed. Returning raw AI output.")

    return {
        "year": "1st Year",
        "mode": "Exploration Mode",
        "result": parsed_result
    }
