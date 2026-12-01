# app.py

import streamlit as st
import pandas as pd

from resume_parser import extract_text_from_pdf
from matching import calculate_match


# Page configuration
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)


# Main title
st.title("📄 AI Resume Screening System")

st.markdown(
    """
    ### Intelligent Resume Analysis & Candidate Ranking

    Upload a job description and multiple resumes to analyze
    candidate relevance using NLP and Machine Learning techniques.
    """
)


# Sidebar
st.sidebar.title("About the System")

st.sidebar.info(
    """
    This system analyzes resumes against a job description.

    Technologies:
    - Python
    - NLP
    - TF-IDF
    - Cosine Similarity
    - Streamlit
    """
)


# Job description
st.header("1. Enter Job Description")

job_description = st.text_area(
    "Paste the job description below:",
    height=250,
    placeholder="Enter the required skills, qualifications and responsibilities..."
)


# Resume upload
st.header("2. Upload Candidate Resumes")

uploaded_resumes = st.file_uploader(
    "Upload multiple PDF resumes",
    type=["pdf"],
    accept_multiple_files=True
)


# Analyze button
if st.button("🔍 Analyze Resumes", type="primary"):

    if not job_description.strip():
        st.error("Please enter a job description.")

    elif not uploaded_resumes:
        st.error("Please upload at least one resume.")

    else:

        results = []

        with st.spinner("Analyzing resumes..."):

            for uploaded_resume in uploaded_resumes:

                resume_text = extract_text_from_pdf(
                    uploaded_resume
                )

                if not resume_text or resume_text.startswith(
                    "Error extracting text:"
                ):
                    st.warning(
                        f"Could not extract text from "
                        f"{uploaded_resume.name}"
                    )
                    continue

                if len(resume_text.strip()) < 20:
                    st.warning(
                        f"No readable text found in "
                        f"{uploaded_resume.name}. "
                        "The PDF may be scanned."
                    )
                    continue

                analysis = calculate_match(
                    job_description,
                    resume_text
                )

                results.append({
                    "Candidate": uploaded_resume.name,
                    "Match Score (%)": analysis["match_score"],
                    "Text Similarity (%)": analysis["text_score"],
                    "Skill Match (%)": analysis["skill_score"],
                    "Matched Skills": ", ".join(
                        analysis["matched_skills"]
                    ),
                    "Skills Not Detected": ", ".join(
                        analysis["missing_skills"]
                    ),
                    "All Extracted Skills": ", ".join(
                        analysis["resume_skills"]
                    )
                })

        if results:

            # Convert results into a DataFrame
            df = pd.DataFrame(results)

            # Sort candidates by score
            df = df.sort_values(
                by="Match Score (%)",
                ascending=False
            ).reset_index(drop=True)

            df.insert(
                0,
                "Rank",
                range(1, len(df) + 1)
            )

            st.success("Resume analysis completed!")

            # Summary
            st.header("3. Screening Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Resumes Analyzed",
                len(df)
            )

            col2.metric(
                "Highest Match",
                f"{df['Match Score (%)'].max():.2f}%"
            )

            col3.metric(
                "Average Match",
                f"{df['Match Score (%)'].mean():.2f}%"
            )

            # Ranking
            st.header("4. Candidate Ranking")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            # Chart
            st.header("5. Candidate Match Scores")

            chart_df = df.set_index("Candidate")[
                ["Match Score (%)"]
            ]

            st.bar_chart(chart_df)

            # Detailed candidate analysis
            st.header("6. Detailed Candidate Analysis")

            for _, row in df.iterrows():

                with st.expander(
                    f"Rank {row['Rank']} - "
                    f"{row['Candidate']} - "
                    f"{row['Match Score (%)']}%"
                ):

                    st.write(
                        "**Overall Match Score:**",
                        f"{row['Match Score (%)']}%"
                    )

                    st.write(
                        "**Text Similarity:**",
                        f"{row['Text Similarity (%)']}%"
                    )

                    st.write(
                        "**Skill Match:**",
                        f"{row['Skill Match (%)']}%"
                    )

                    st.write(
                        "**Matched Skills:**",
                        row["Matched Skills"] or "None detected"
                    )

                    st.write(
                        "**Skills Not Detected:**",
                        row["Skills Not Detected"] or "None"
                    )

                    st.write(
                        "**All Extracted Skills:**",
                        row["All Extracted Skills"] or "None detected"
                    )

            # Download report
            st.header("7. Download Screening Report")

            csv_data = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Candidate Report",
                data=csv_data,
                file_name="resume_screening_report.csv",
                mime="text/csv"
            )

            st.caption(
                "Matching scores are relevance indicators, "
                "not hiring decisions. Review resumes manually "
                "before making recruitment decisions."
            )

        else:

            st.error(
                "No readable resume text was found. "
                "Try text-based PDF resumes."
            )