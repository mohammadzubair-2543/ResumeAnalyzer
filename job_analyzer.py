
import re
from skill_extractor import extract_skills


def get_field(text, patterns, default="Not detected"):

    for line in text.splitlines():

        # Remove leading bullets and spaces
        line = re.sub(r"^\s*[-•]\s*", "", line).strip()

        for pattern in patterns:
            match = re.match(pattern, line, re.IGNORECASE)

            if match:
                return match.group(1).strip()

    return default


def analyze_job_description(text, catalog=None):

    # Extract technical skills
    skills = extract_skills(text, catalog)

    # Extract job details
    title = get_field(
    text,
    [r"Job Role\s*:\s*(.+)", r"Job Title\s*:\s*(.+)", r"Position\s*:\s*(.+)"]
)

    company = get_field(
    text,
    [r"Company Name\s*:\s*(.+)", r"Company\s*:\s*(.+)"]
)

    location = get_field(
    text,
    [r"Job Location\s*:\s*(.+)", r"Location\s*:\s*(.+)"]
)

    duration = get_field(
    text,
    [r"Internship Duration\s*:\s*(.+)"]
)

    # Identify required and preferred skills
    lower = text.lower()

    preferred_markers = (
        "preferred",
        "nice to have",
        "bonus",
        "good to have"
    )

    required = []
    preferred = []

    for skill in skills:

        positions = [
            m.start()
            for m in re.finditer(re.escape(skill.lower()), lower)
        ]

        context = " ".join(
            lower[max(0, p - 100):p + len(skill) + 100]
            for p in positions
        )

        if any(marker in context for marker in preferred_markers):
            preferred.append(skill)
        else:
            required.append(skill)

    # Extract responsibilities from the correct section
    lines = text.splitlines()

    responsibility_lines = []
    inside_section = False

    for line in lines:

        # Find the Expected Job Responsibilities heading
        if re.search(
            r"^\s*\d*\.?\s*Expected Job Responsibilities\s*$",
            line,
            re.IGNORECASE
        ):
            inside_section = True
            continue

        # Stop when the next numbered section begins
        if inside_section and re.match(r"^\s*\d+\.\s+", line):
            break

        # Extract only bullet-pointed responsibilities
        if inside_section and re.match(r"^\s*[-•]\s+", line):

            responsibility = re.sub(
                r"^\s*[-•]\s*",
                "",
                line
            ).strip()

            if responsibility:
                responsibility_lines.append(responsibility)

    return {
        "job_title": title,
        "company": company,
        "location": location,
        "duration": duration,
        "skills": list(skills),
        "required_skills": required,
        "preferred_skills": preferred,
        "responsibilities": responsibility_lines[:5]
    }
