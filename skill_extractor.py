import json
from pathlib import Path
import re

SKILLS_PATH = Path(__file__).parent / "data" / "skills.json"

def load_skills(path=SKILLS_PATH):
    with open(path, encoding="utf-8") as file:
        return json.load(file)

def _contains_phrase(text, phrase):
    # Boundaries avoid matching short skills inside unrelated words.
    pattern = r"(?<![a-z0-9])" + re.escape(phrase.lower()) + r"(?![a-z0-9])"
    return re.search(pattern, text.lower()) is not None

def extract_skills(text, catalog=None):
    catalog = catalog or load_skills()
    found = {}
    for category, entries in catalog.items():
        for canonical, aliases in entries.items():
            terms = [canonical] + aliases
            if any(_contains_phrase(text, term) for term in terms):
                found[canonical] = category
    return found
