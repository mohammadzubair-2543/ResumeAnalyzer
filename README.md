# AI-Powered Resume Analyzer & Intelligent Job Matcher

A Streamlit application that compares a PDF/DOCX resume with a job description, extracts skills, computes explainable TF-IDF and skill-alignment scores, identifies skill gaps, and optionally uses Google Gemini for tailored recommendations.

## Problem and objectives
Applicants often struggle to map resume evidence to a job description. This project provides an explainable first-pass comparison, highlights detected gaps, and supports interview preparation. The score is an alignment indicator—not a hiring probability.

## Features
- PDF and DOCX text extraction (text-based PDFs; OCR is not included).
- Configurable skill dictionary with aliases and token-aware matching.
- Job description skill extraction and required/preferred grouping heuristics.
- TF-IDF cosine similarity and weighted skill coverage.
- Optional Gemini recommendations with a rule-based fallback.
- Interview question bank and downloadable PDF report.
- Automated tests; uploads are processed in memory by default.

## Technology stack
Python, Streamlit, PyPDF, python-docx, scikit-learn, Google GenAI SDK (Interactions API), python-dotenv, ReportLab, pytest.

## Architecture and workflow
`app.py` orchestrates the UI. `resume_parser.py` extracts text; `text_preprocessor.py` normalises it; `skill_extractor.py` identifies catalogued skills; `job_analyzer.py` classifies job skills; `matcher.py` computes scores; `ai_analyzer.py` calls the Google GenAI Interactions API or fallback rules; `interview_generator.py` prepares questions; `report_generator.py` creates the PDF.

## Setup (Windows / VS Code)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit `.env` with a key from https://aistudio.google.com/ and a model currently enabled for your account. `GEMINI_MODEL` is configurable; do not commit `.env`. The code uses `client.interactions.create()` and JSON response formatting from the current SDK documentation. If your installed SDK/account does not expose the Interactions API yet, upgrade `google-genai` and verify model availability in AI Studio.

## Run
```powershell
streamlit run app.py
```

## Tests
```powershell
pytest -v
```
Tests do not need a Gemini key.

## Scoring
The current implementation uses 50% TF-IDF cosine similarity and 50% weighted skill coverage. Mandatory skills count twice as much as preferred skills. Semantic embeddings are not currently enabled; the score is therefore recalibrated over the two available signals. Scores are not probabilities of employment.

## Privacy and limitations
Files are read in memory and are not intentionally persisted by this app. Do not upload sensitive documents to a hosted deployment unless its privacy practices are understood. PDF OCR is not implemented. Skill extraction is dictionary-based and can miss synonyms or infer context imperfectly. Required/preferred classification is heuristic and should be reviewed. Candidate name extraction uses the first non-empty line as a rough estimate. Gemini output may be unavailable or imperfect; rule-based recommendations remain available.

## Screenshots
Add screenshots of your own local run here. Do not include real personal resumes or API keys.

## Sample input and output
Input: a resume containing Python and Streamlit; a job description mentioning Python, SQL, and Streamlit.
Output: matching skills can include Python/Streamlit; SQL may be flagged missing if absent. Actual scores depend on the supplied text and skill catalog.

## Future enhancements
Add validated semantic embeddings, OCR, richer section parsing, configurable skill taxonomy, role-specific question generation, and evaluation against labelled resume/job pairs.

## Author
Mohammad Zubair — B.Tech Artificial Intelligence and Machine Learning student. GitHub: https://github.com/mohammadzubair-2543
