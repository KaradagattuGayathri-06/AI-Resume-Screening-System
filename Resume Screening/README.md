# AI Resume Screening System

## Project Overview

The AI Resume Screening System is a Python-based application
that analyzes multiple resumes against a given job description.

It uses NLP techniques, TF-IDF vectorization and cosine
similarity to compare candidate resumes with job requirements.

The system extracts skills, calculates matching scores,
ranks candidates and generates a downloadable report.

## Features

- Upload multiple PDF resumes
- Enter a job description
- Extract resume text
- Identify relevant skills
- Calculate TF-IDF text similarity
- Calculate skill matching scores
- Rank candidates
- Visualize candidate scores
- Download screening reports

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- PyMuPDF
- NLP
- TF-IDF
- Cosine Similarity

## Installation

1. Clone the repository.

2. Install the required packages:

   pip install -r requirements.txt

3. Run the application:

   streamlit run app.py

4. Open the application in your browser.

## Disclaimer

This application is a decision-support tool.
Matching scores are not hiring decisions.
Recruiters should manually review all candidates.