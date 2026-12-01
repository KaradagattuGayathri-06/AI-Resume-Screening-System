# matching.py

import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILLS = [
    "python", "java", "c", "c++", "sql",
    "machine learning", "deep learning",
    "artificial intelligence", "data science",
    "data analysis", "pandas", "numpy",
    "scikit-learn", "tensorflow", "pytorch",
    "nlp", "natural language processing",
    "html", "css", "javascript",
    "react", "node.js", "flask", "django",
    "streamlit", "git", "github",
    "cloud computing", "aws", "azure",
    "docker", "linux", "mongodb",
    "mysql", "communication", "leadership",
    "problem solving", "computer vision",
    "statistics", "excel", "power bi",
    "tableau", "data structures",
    "algorithms", "oop"
]


def clean_text(text):
    """Clean text for matching."""

    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def extract_skills(text):
    """Extract skills from text using a predefined skills list."""

    text = clean_text(text)
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(set(found_skills))


def calculate_similarity(job_description, resume_text):
    """Calculate TF-IDF cosine similarity between job description and resume."""

    documents = [
        clean_text(job_description),
        clean_text(resume_text)
    ]

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]

    return float(similarity * 100)


def calculate_match(job_description, resume_text):
    """Calculate combined job and resume matching score."""

    job_skills = extract_skills(job_description)
    resume_skills = extract_skills(resume_text)

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    if job_skills:
        skill_score = (
            len(matched_skills) / len(job_skills)
        ) * 100
    else:
        skill_score = 0

    text_score = calculate_similarity(
        job_description,
        resume_text
    )

    # Weighted relevance score
    final_score = (0.6 * skill_score) + (0.4 * text_score)

    return {
        "match_score": round(final_score, 2),
        "text_score": round(text_score, 2),
        "skill_score": round(skill_score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "resume_skills": resume_skills,
        "job_skills": job_skills
    }