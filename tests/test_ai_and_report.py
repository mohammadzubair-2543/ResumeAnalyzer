from ai_analyzer import generate_recommendations
from interview_generator import generate_interview_questions
from report_generator import create_pdf_report


def sample_match():
    return {
        "overall_score": 55.0, "text_similarity": 60.0, "skill_score": 50.0,
        "matching_skills": ["Python"], "missing_required": ["SQL"],
        "missing_preferred": [], "additional_skills": [],
        "scoring_note": "test score"
    }


def test_gemini_unconfigured_uses_rule_fallback(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GEMINI_MODEL", raising=False)
    result = generate_recommendations("Python resume", "Python SQL job", sample_match())
    assert result["source"].startswith("Rule-based fallback")
    assert "strengths" in result["sections"]


def test_interview_fallback_has_five_per_category(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GEMINI_MODEL", raising=False)
    result = generate_interview_questions("resume", "job")
    assert len(result) == 5
    assert all(len(items) == 5 for items in result.values())


def test_pdf_report_is_generated():
    result = {
        "candidate": {"name": "Test Candidate"},
        "job": {"job_title": "Python Developer"},
        "match": sample_match(),
        "ai": {"source": "Rule fallback", "sections": {"strengths": ["Python found"]}},
        "interview": {"Python": [{"question": "What is Python?", "answer": "A language.", "concepts": "Basics"}]}
    }
    pdf = create_pdf_report(result)
    assert pdf.startswith(b"%PDF")
