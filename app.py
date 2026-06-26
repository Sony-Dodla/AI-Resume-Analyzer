import streamlit as st
from pdfminer.high_level import extract_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
import re

nltk.download('stopwords')
from nltk.corpus import stopwords


# -------- Resume Text Extraction --------
def extract_resume_text(uploaded_file):

    with open("resume.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    text = extract_text("resume.pdf")

    return text


# -------- Clean Text --------
def clean_text(text):

    text = text.lower()
    text = re.sub('[^a-zA-Z]', ' ', text)

    words = text.split()

    filtered_words = [
        word for word in words
        if word not in stopwords.words('english')
    ]

    return " ".join(filtered_words)


# -------- Similarity Score --------
def calculate_similarity(resume, job_desc):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([resume, job_desc])

    similarity = cosine_similarity(vectors)[0][1]

    return round(similarity * 100, 2)


# -------- Skill Extraction --------
def extract_skills(text):

    skills_list = [
        "python","java","sql","machine learning","data science",
        "deep learning","nlp","html","css","javascript","react",
        "tensorflow","pandas","numpy","git","github","docker"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills


# -------- Missing Skills --------
def missing_skills(job_desc, resume_skills):

    job_desc = job_desc.lower()

    required_skills = []

    skills_list = [
        "python","java","sql","machine learning","data science",
        "deep learning","nlp","html","css","javascript","react",
        "tensorflow","pandas","numpy","git","github","docker"
    ]

    for skill in skills_list:
        if skill in job_desc:
            required_skills.append(skill)

    missing = list(set(required_skills) - set(resume_skills))

    return missing


# -------- Resume Improvement Suggestions --------
def resume_suggestions(score, missing):

    suggestions = []

    if score < 50:
        suggestions.append("Your resume has a low match score. Try adding more keywords from the job description.")

    elif score < 75:
        suggestions.append("Your resume partially matches the job description. Highlight relevant skills and projects more clearly.")

    else:
        suggestions.append("Good match! Improve further by adding measurable achievements and project outcomes.")

    if len(missing) > 0:
        suggestions.append("Consider adding these skills if you have experience: " + ", ".join(missing))

    suggestions.append("Add a strong professional summary at the top of your resume.")
    suggestions.append("Mention relevant projects along with technologies used.")
    suggestions.append("Include certifications, internships, or achievements related to the role.")
    suggestions.append("Use action words like developed, implemented, optimized, designed.")

    return suggestions


# -------- PAGE SETTINGS --------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 AI Resume Analyzer")
st.write("Analyze how well your resume matches a job description.")

col1, col2 = st.columns(2)

with col1:
    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

with col2:
    job_description = st.text_area("Paste Job Description")


if st.button("Analyze Resume"):

    if resume_file is not None and job_description != "":

        resume_text = extract_resume_text(resume_file)

        cleaned_resume = clean_text(resume_text)

        cleaned_job = clean_text(job_description)

        score = calculate_similarity(cleaned_resume, cleaned_job)

        skills = extract_skills(resume_text)

        missing = missing_skills(job_description, skills)

        suggestions = resume_suggestions(score, missing)


        st.subheader("Resume Match Score")

        st.progress(score / 100)

        st.write(f"**Match Score: {score}%**")


        st.subheader("Skills Found in Resume")

        if len(skills) > 0:
            st.success(", ".join(skills))
        else:
            st.warning("No major skills detected.")


        st.subheader("Missing Skills (Based on Job Description)")

        if len(missing) > 0:
            st.error(", ".join(missing))
        else:
            st.success("No major skills missing 🎉")


        st.subheader("Resume Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric("Match Score", f"{score}%")
        col2.metric("Skills Found", len(skills))
        col3.metric("Missing Skills", len(missing))



        st.subheader("Suggestions to Improve Your Resume")

        for suggestion in suggestions:
            st.write("•", suggestion)


    else:

        st.warning("Please upload a resume and paste a job description.")