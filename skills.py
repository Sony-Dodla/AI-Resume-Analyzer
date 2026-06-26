def extract_skills(resume_text):

    # List of common technical skills
    skills_list = [
        "python",
        "java",
        "c",
        "c++",
        "sql",
        "html",
        "css",
        "javascript",
        "react",
        "nodejs",
        "machine learning",
        "deep learning",
        "data science",
        "data analysis",
        "nlp",
        "tensorflow",
        "pytorch",
        "pandas",
        "numpy",
        "scikit learn",
        "git",
        "github",
        "docker",
        "kubernetes",
        "aws",
        "flask",
        "django"
    ]

    # Convert resume text to lowercase
    resume_text = resume_text.lower()

    detected_skills = []

    # Check if skill exists in resume text
    for skill in skills_list:
        if skill in resume_text:
            detected_skills.append(skill)

    return detected_skills