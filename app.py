import streamlit as st
from ats_analyzer import calculate_ats_score
from resume_parser import extract_resume_text, extract_candidate_info
from text_preprocessor import clean_text
from skill_extractor import load_skills, extract_skills
from job_analyzer import analyze_job_description
from matcher import calculate_match
from ai_analyzer import generate_recommendations
from interview_generator import generate_interview_questions
from report_generator import create_pdf_report

st.set_page_config(page_title="AI-Powered Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI-Powered Resume Analyzer")
st.caption("Explainable resume-to-job matching with optional Gemini-powered guidance.")

with st.sidebar:
    st.header("About this tool")
    st.write("Scores indicate text and skill alignment—not the probability of getting hired.")
    st.info("Privacy: files are processed in memory and are not saved by this app. Avoid uploading highly sensitive information.")

uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "docx"])
job_description = st.text_area("Paste the job description", height=240, placeholder="Paste the complete job description here...")
analyze = st.button("Analyze resume", type="primary", disabled=uploaded_file is None or not job_description.strip())

if analyze:
    try:
        resume_text = extract_resume_text(uploaded_file)
        cleaned_resume = clean_text(resume_text)
        cleaned_job = clean_text(job_description)
        skills_catalog = load_skills()
        resume_skills = extract_skills(cleaned_resume, skills_catalog)
        job_data = analyze_job_description(job_description, skills_catalog)        
        match = calculate_match(cleaned_resume, cleaned_job, resume_skills, job_data)
        candidate = extract_candidate_info(resume_text)
        ats = calculate_ats_score(resume_text, candidate, match)
        ai_result = generate_recommendations(resume_text, job_description, match)
        interview = generate_interview_questions(resume_text, job_description)
        result = {"candidate": candidate, "job": job_data, "match": match, "ats": ats, "ai": ai_result, "interview": interview}
        st.session_state["analysis_result"] = result
        st.session_state["resume_text"] = resume_text
        st.session_state["job_description"] = job_description
    except Exception as exc:
        st.error(f"Analysis could not be completed: {exc}")

result = st.session_state.get("analysis_result")
if result:
    match = result["match"]
    st.divider()
    st.subheader("Compatibility overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Overall compatibility", f'{match["overall_score"]:.1f}%')
    c2.metric("Text similarity", f'{match["text_similarity"]:.1f}%')
    c3.metric("Skill match", f'{match["skill_score"]:.1f}%')
    st.progress(int(match["overall_score"]))
    st.caption(match["scoring_note"])
    st.divider()

    st.subheader("ATS Readiness Estimate")

    ats = result["ats"]

    a1, a2 = st.columns([1, 2])

    with a1:
        st.metric("Estimated ATS Score", f'{ats["score"]}/100')
        st.progress(int(ats["score"]))

    with a2:
        st.markdown("**Score breakdown**")

        for criterion, points in ats["breakdown"].items():
            st.write(f"**{criterion}:** {points} / " +
                     str({
                         "Job skill alignment": 50,
                         "Resume section completeness": 25,
                         "Contact information": 15,
                         "Text readability": 10
                     }[criterion]))

    st.write("**Detected resume sections:**",
             ", ".join(ats["detected_sections"]) or "None")

    st.write("**Sections to consider adding:**",
             ", ".join(ats["missing_sections"]) or "None")

    st.caption(
        "This is a rule-based ATS-style estimate, not an actual employer ATS score."
    )

    left, right = st.columns(2)
    with left:
        st.markdown("#### Matching skills")
        st.write(", ".join(match["matching_skills"]) or "No matching skills identified.")
        st.markdown("#### Missing mandatory skills")
        st.write(", ".join(match["missing_required"]) or "None identified.")
    with right:
        st.markdown("#### Missing preferred skills")
        st.write(", ".join(match["missing_preferred"]) or "None identified.")
        st.markdown("#### Additional resume skills")
        st.write(", ".join(match["additional_skills"]) or "None identified.")

    
    st.subheader("Job Overview")

    job = result["job"]

    st.markdown(f"### {job['job_title']}")

    st.caption(
        f"{job['company']} · {job['location']} · {job['duration']}"
    )

    st.markdown("**Key Technical Skills**")

    if job["skills"]:
        st.write(" · ".join(job["skills"][:12]))
    else:
        st.write("No technical skills detected.")

    st.markdown("**Key Responsibilities**")

    if job["responsibilities"]:
        for responsibility in job["responsibilities"]:
            st.markdown(f"- {responsibility}")
    else:
        st.write("No responsibilities confidently detected.")

    with st.expander("View Full Job Description"):
        st.write(st.session_state["job_description"])

    st.subheader("Recommendations")
    st.caption("Source: " + result["ai"]["source"])
    for section, content in result["ai"]["sections"].items():
        with st.expander(section.replace("_", " ").title(), expanded=True):
            if isinstance(content, list):
                for item in content:
                    st.write(f"• {item}")
            else:
                st.write(content)

    st.subheader("Interview preparation")
    for category, questions in result["interview"].items():
        with st.expander(category):
            for item in questions:
                st.markdown(f'**Q: {item["question"]}**')
                st.write("Answer:", item["answer"])
                st.write("Remember:", item["concepts"])

    pdf_bytes = create_pdf_report(result)
    st.download_button("Download analysis report (PDF)", pdf_bytes, "resume_analysis_report.pdf", "application/pdf")
