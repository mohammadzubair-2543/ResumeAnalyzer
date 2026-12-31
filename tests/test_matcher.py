from matcher import calculate_match

def test_match_scores_and_missing_skills():
    data = {"required_skills":["Python","SQL"],"preferred_skills":["Streamlit"]}
    result = calculate_match("Python Streamlit project", "Python SQL Streamlit role",
                             {"Python":"Programming","Streamlit":"Web"}, data)
    assert 0 <= result["overall_score"] <= 100
    assert result["missing_required"] == ["SQL"]
    assert result["matching_skills"] == ["Python","Streamlit"]

def test_empty_skill_target_is_safe():
    result = calculate_match("python", "developer", {}, {"required_skills":[],"preferred_skills":[]})
    assert result["skill_score"] == 0
