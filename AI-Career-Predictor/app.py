"""Streamlit app for AI Career Path Predictor."""

import streamlit as st

from utils import (
    compute_skill_gap,
    generate_career_roadmap,
    load_or_train_artifacts,
    recommend_careers,
)

st.set_page_config(page_title="AI Career Path Predictor", page_icon="🎯", layout="centered")

st.title("🎯 AI Career Path Predictor")
st.write(
    "Predict suitable career paths from your skills, interests, and personality traits "
    "using clustering + recommendation logic."
)

with st.spinner("Loading model artifacts..."):
    artifacts = load_or_train_artifacts()

st.subheader("Input Your Profile")
skills_input = st.text_area(
    "Skills (comma separated)",
    placeholder="Example: Python, SQL, machine learning, statistics",
)
interest_input = st.selectbox(
    "Interests",
    ["Tech", "Business", "Design", "Marketing", "Finance"],
)
personality_input = st.selectbox(
    "Personality",
    ["Analytical", "Creative", "Leadership", "Collaborative"],
)

predict_clicked = st.button("Predict Career Paths", type="primary")

if predict_clicked:
    if not skills_input.strip():
        st.warning("Please enter at least one skill.")
    else:
        careers, cluster_id = recommend_careers(
            user_skills=skills_input,
            interest=interest_input,
            personality=personality_input,
            artifacts=artifacts,
        )

        if not careers:
            st.error("No recommendations found. Try adding more specific skills.")
        else:
            st.success(f"Profile mapped to cluster #{cluster_id}.")
            st.subheader("Top 3 Career Recommendations")
            for idx, career in enumerate(careers, start=1):
                st.markdown(f"**{idx}. {career}**")

            st.subheader("Skill Gap Analysis")
            for career in careers:
                missing_skills = compute_skill_gap(skills_input, career, artifacts)
                st.markdown(f"### {career}")
                if missing_skills:
                    st.write("Missing skills to prioritize:")
                    st.write(", ".join(missing_skills))
                else:
                    st.write("Great! You already have most core skills for this path.")

            st.subheader("Career Roadmaps")
            for career in careers:
                missing_skills = compute_skill_gap(skills_input, career, artifacts)
                roadmap_steps = generate_career_roadmap(career, missing_skills)
                st.markdown(f"### Roadmap for {career}")
                for step_idx, step in enumerate(roadmap_steps, start=1):
                    st.write(f"{step_idx}. {step}")

st.caption("Built with Python, scikit-learn, and Streamlit.")
