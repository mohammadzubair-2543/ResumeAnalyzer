# AI-Powered Resume Analyzer & Intelligent Job Matcher

An AI-powered resume analysis application that compares PDF/DOCX resumes against job descriptions, evaluates job compatibility, identifies skill gaps, estimates ATS readiness, and generates personalized career recommendations using Google Gemini.

## 🚀 Live Demo

**Try the application here:** [OPEN LIVE APPLICATION](https://ai-resume-analyzer-zubair.streamlit.app/)

Upload your resume, paste a job description, and explore your resume analysis instantly.

## 📌 Project Overview

Applicants often struggle to understand how well their resumes align with specific job requirements. This project addresses that challenge by providing an explainable resume-to-job comparison system.

It combines traditional NLP and machine learning techniques with Generative AI to help candidates identify skill gaps, improve their resumes, and prepare for interviews.

**Important:** Compatibility and ATS readiness scores are analytical estimates, not hiring probabilities or actual scores from proprietary ATS platforms.

## ✨ Features

- **Resume Parsing:** Extract text from PDF and DOCX documents.
- **Skill Extraction:** Identify technical skills using a configurable JSON skill dictionary and aliases.
- **Job Description Analysis:** Extract job titles, company details, technical skills, and key responsibilities.
- **Resume Matching:** Calculate TF-IDF cosine similarity and weighted skill alignment.
- **Skill Gap Analysis:** Identify matching, missing mandatory, missing preferred, and additional skills.
- **ATS Readiness Estimation:** Evaluate job skill alignment, resume section completeness, contact information, and text readability.
- **Gemini-Powered Recommendations:** Generate personalized strengths, weaknesses, project suggestions, grammar corrections, ATS keywords, and learning roadmaps.
- **Rule-Based Fallback:** Provide basic recommendations when Gemini is unavailable.
- **Interview Preparation:** Generate role-specific technical and HR interview questions.
- **PDF Report:** Download a report containing the analysis results.
- **Automated Testing:** Unit tests using pytest.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| NLP & Machine Learning | Scikit-learn, TF-IDF, Cosine Similarity |
| Generative AI | Google Gemini API |
| Document Processing | PyPDF, python-docx |
| Data Handling | JSON |
| PDF Generation | ReportLab |
| Environment Management | python-dotenv |
| Testing | pytest |
| Version Control | Git, GitHub |

## 🏗️ Architecture and Workflow

The application follows a modular architecture.

1. `app.py` – Streamlit interface and application orchestration.
2. `resume_parser.py` – Extracts text and candidate information from uploaded resumes.
3. `text_preprocessor.py` – Normalizes and cleans extracted text.
4. `skill_extractor.py` – Identifies skills using a configurable skill catalog.
5. `job_analyzer.py` – Extracts job information, skills, and responsibilities.
6. `matcher.py` – Calculates TF-IDF similarity and weighted skill alignment.
7. `ats_analyzer.py` – Calculates an explainable ATS-style readiness estimate.
8. `ai_analyzer.py` – Generates Gemini-powered recommendations with a rule-based fallback.
9. `interview_generator.py` – Generates interview preparation questions.
10. `report_generator.py` – Creates downloadable PDF analysis reports.

### Application Workflow

Resume + Job Description → Text Extraction → Text Preprocessing → Skill Extraction → Job Analysis → Resume Matching → ATS Analysis → Gemini Recommendations → Interview Preparation → PDF Report

## ⚙️ Local Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key (optional, for AI-powered recommendations)

### 1. Clone the repository

```bash
git clone https://github.com/mohammadzubair-2543/ResumeAnalyzer.git
cd ResumeAnalyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Obtain your API key from [Google AI Studio](https://aistudio.google.com/).

The Gemini API key is optional. Without it, the application uses its rule-based fallback.

**Security:** Never commit `.env` or expose API keys in public repositories.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Running Tests

Execute the automated test suite:

```bash
python -m pytest -v
```

The tests validate core functionality, including resume parsing, skill extraction, matching, and AI analyzer behavior.

## 📊 Scoring Methodology

### Resume Compatibility Score

The current implementation combines two scoring signals:

- TF-IDF text similarity: 50%
- Weighted skill coverage: 50%

Mandatory skills receive twice the weight of preferred skills.

Semantic embeddings are not currently enabled.

### ATS Readiness Estimate

The ATS-style score is calculated using four components:

| Component | Weight |
|---|---:|
| Job skill alignment | 50 |
| Resume section completeness | 25 |
| Contact information | 15 |
| Text readability | 10 |
| **Total** | **100** |

This is a transparent, rule-based estimate and does not represent the score assigned by an actual employer's ATS.

## 🔒 Privacy and Limitations

- Uploaded documents are processed in memory and are not intentionally saved by the application.
- Hosted deployments involve third-party infrastructure and external AI API processing. Avoid uploading highly sensitive documents.
- Scanned PDFs requiring OCR are not supported.
- Skill extraction depends on the configured dictionary and aliases.
- Required/preferred skill classification uses heuristics.
- Candidate name extraction is a basic approximation.
- Gemini-generated recommendations may occasionally be incomplete or inaccurate.
- ATS readiness is an estimate, not a proprietary ATS evaluation.

## 🔮 Future Enhancements

- Semantic similarity using validated sentence embeddings.
- OCR support for scanned resumes.
- Improved resume section and information extraction.
- Expanded skill taxonomy and synonym detection.
- More advanced role-specific interview preparation.
- Evaluation against labelled resume/job description datasets.



