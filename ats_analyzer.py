
import re


def calculate_ats_score(resume_text, candidate, match):
    """
    Calculate a transparent ATS-style readiness estimate.
    This is a heuristic score, not a score from a real ATS platform.
    """

    # 1. Job skill alignment: 50 marks
    skill_score = float(match.get("skill_score", 0))
    skill_points = skill_score * 0.50

    # 2. Resume section completeness: 25 marks
    section_patterns = {
        "Education": r"(?im)^\s*education\s*$",
        "Experience": r"(?im)^\s*(work\s+experience|professional\s+experience|experience|internship(?:\s+experience)?)\s*$",
        "Projects": r"(?im)^\s*(academic\s+projects|personal\s+projects|projects)\s*$",
        "Skills": r"(?im)^\s*(technical\s+skills|core\s+skills|skills|technical\s+expertise)\s*$",
        "Certifications": r"(?im)^\s*(certifications|certificates|licenses\s+and\s+certifications)\s*$"
    }

    detected_sections = []

    for section, pattern in section_patterns.items():
        if re.search(pattern, resume_text):
            detected_sections.append(section)

    section_score = (len(detected_sections) / len(section_patterns)) * 25

    # 3. Contact information: 15 marks
    contact_score = 0

    if candidate.get("email"):
        contact_score += 7.5

    if candidate.get("phone"):
        contact_score += 7.5

    # 4. Text extraction/readability: 10 marks
    text_length = len(resume_text.strip())

    if text_length >= 300:
        readability_score = 10
    elif text_length >= 100:
        readability_score = 5
    else:
        readability_score = 0

    # Final score
    total_score = (
        skill_points
        + section_score
        + contact_score
        + readability_score
    )

    all_sections = set(section_patterns.keys())
    missing_sections = sorted(all_sections - set(detected_sections))

    return {
        "score": round(total_score, 1),
        "breakdown": {
            "Job skill alignment": round(skill_points, 1),
            "Resume section completeness": round(section_score, 1),
            "Contact information": round(contact_score, 1),
            "Text readability": round(readability_score, 1)
        },
        "detected_sections": detected_sections,
        "missing_sections": missing_sections
    }
