from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match(resume_text, job_text, resume_skills, job_data):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform([resume_text, job_text])
    text_score = float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100)
    required = set(job_data.get("required_skills", []))
    preferred = set(job_data.get("preferred_skills", []))
    resume_set = set(resume_skills)
    target = required | preferred
    matched = sorted(resume_set & target)
    missing_required = sorted(required - resume_set)
    missing_preferred = sorted(preferred - resume_set)
    additional = sorted(resume_set - target)
    # Skill score weights mandatory skills twice as much as preferred skills.
    denominator = 2 * len(required) + len(preferred)
    numerator = 2 * len(required & resume_set) + len(preferred & resume_set)
    skill_score = (numerator / denominator * 100) if denominator else 0.0
    # Semantic model is optional. The transparent fallback renormalises the two available signals.
    overall = 0.5 * text_score + 0.5 * skill_score
    return {"overall_score": overall, "text_similarity": text_score, "skill_score": skill_score,
            "semantic_similarity": None, "matching_skills": matched, "missing_required": missing_required,
            "missing_preferred": missing_preferred, "additional_skills": additional,
            "scoring_note": "Fallback score: 50% TF-IDF text similarity + 50% weighted skill coverage. Semantic similarity is not enabled."}
