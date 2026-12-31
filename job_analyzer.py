import re
from skill_extractor import extract_skills

def analyze_job_description(text, catalog=None):
    skills = extract_skills(text, catalog)
    lines = [line.strip(" •-\t") for line in text.splitlines() if line.strip()]
    title = lines[0][:100] if lines else "Not detected"
    required_markers = ("required", "must have", "mandatory", "minimum qualifications", "requirements")
    preferred_markers = ("preferred", "nice to have", "bonus", "good to have")
    lower = text.lower()
    required = []
    preferred = []
    for skill in skills:
        positions = [m.start() for m in re.finditer(re.escape(skill.lower()), lower)]
        context = " ".join(lower[max(0, p-100):p+len(skill)+100] for p in positions)
        if any(marker in context for marker in preferred_markers):
            preferred.append(skill)
        else:
            required.append(skill)
    responsibility_lines = [line for line in lines if re.search(r"\b(develop|build|design|maintain|analyse|analyze|implement|collaborate|deploy|create)\b", line, re.I)]
    return {"job_title": title, "skills": list(skills), "required_skills": required, "preferred_skills": preferred,
            "responsibilities": responsibility_lines[:8]}
