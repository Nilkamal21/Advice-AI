from ai.cohere_engine import career_mentor
import json
import re

def analyze_other_year(data):
    year = data.get("year")
    domain = data.get("domain")
    skill_level = data.get("skill_level")
    aptitude_level = data.get("aptitude_level")
    projects_count = data.get("projects_count")
    project_quality = data.get("project_quality")
    practice_consistency = data.get("practice_consistency")
    internship = data.get("internship")
    interview_exposure = data.get("interview_exposure")

    prompt = f"""
You are an honest, calm, and realistic career mentor.

Student details:
Year: {year}
Domain: {domain}
Skill level: {skill_level}
Aptitude level: {aptitude_level}
Projects count: {projects_count}
Project quality: {project_quality}
Practice consistency: {practice_consistency}
Internship experience: {internship}
Interview exposure: {interview_exposure}

Respond ONLY in valid JSON.
Do NOT use markdown.
Do NOT wrap the response in ```json.
Each point must be a full sentence that a weak student can clearly understand.

Required JSON format:
{{
  "readiness_status": "On Track or At Risk",

  "why": [
    "Clear reasons written in simple language"
  ],

  "what_to_do_next": [
    "3 to 5 clear actionable steps written as sentences"
  ],

  "project_suggestions": [
    "2 or 3 strong domain-specific project ideas"
  ],

  "what_to_learn_next_4_months": [
    "Clear learning focus written as sentences"
  ],

  "dsa_guidance": {{
    "is_required": true or false,
    "daily_target": "Explain how many DSA problems per day based on year"
  }},

  "aptitude_guidance": {{
    "daily_target": "Daily aptitude practice advice written as a sentence"
  }},

  "internship_strategy": {{
    "how_to_apply": [
      "Exact platforms and methods explained clearly"
    ],
    "weekly_plan": "Clear weekly application plan written as a sentence"
  }},

  "job_strategy": {{
    "what_to_apply_for": [],
    "where_to_apply": [],
    "weekly_plan": ""
  }},

  "resume_guidance": [
    "ATS-friendly resume instructions written clearly"
  ],

  "free_learning_resources": {{
    "technical": [],
    "aptitude": [],
    "dsa": []
  }}
}}

Rules:
- Advice must strictly match the academic year
- No fear or judgement language
- Do not recommend paid courses
- If year is 4th year, prioritize job applications over internships
"""

    ai_output = career_mentor(prompt)

    parsed_result = ai_output

    try:
        # Remove ```json or ``` if AI accidentally adds them
        cleaned_output = re.sub(r"```json|```", "", ai_output).strip()
        parsed_result = json.loads(cleaned_output)
    except Exception as e:
        print("⚠️ JSON parsing failed, returning raw AI output")
        print(e)

    return {
        "year": year,
        "mode": "Guided Mode",
        "result": parsed_result
    }
