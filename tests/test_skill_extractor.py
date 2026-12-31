from skill_extractor import extract_skills

def test_alias_and_case_insensitive():
    found = extract_skills("Experienced in PYTHON and sklearn.")
    assert "Python" in found and "Scikit-learn" in found

def test_no_substring_false_positive():
    found = extract_skills("I enjoy camping.")
    assert "C" not in found

def test_duplicate_removed():
    found = extract_skills("Python, python, PY")
    assert list(found).count("Python") == 1
